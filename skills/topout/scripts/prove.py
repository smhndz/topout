#!/usr/bin/env python3
"""Prove that a system holds: attack it, load it, and check its look.

    prove.py attack CONFIG
    prove.py load CONFIG --users 200 [--seconds 30] [--pid SERVER_PID]
    prove.py look FOLDER

Python 3.8+, no dependencies. CONFIG is described in references/security.md.
Exit code 0: nothing failed. 1: something failed. 2: the check could not run.
"""
import argparse
import concurrent.futures
import http.client
import ipaddress
import json
import os
import random
import re
import socket
import subprocess
import sys
import threading
import time
from urllib.parse import urlencode, urlsplit


class Problem(Exception):
    """The check could not run."""


# ---------- requests ----------

class Answer:
    def __init__(self, status, headers, body):
        self.status, self.headers, self.body = status, headers, body

    def all(self, name):
        return [v for k, v in self.headers if k.lower() == name.lower()]

    def get(self, name):
        return ", ".join(self.all(name))


class Site:
    def __init__(self, base):
        parts = urlsplit(base)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            raise Problem("base must be an http address, not %r" % base)
        self.https, self.host = parts.scheme == "https", parts.hostname
        self.port = parts.port or (443 if self.https else 80)
        self.prefix = parts.path.rstrip("/")
        try:
            found = {info[4][0] for info in socket.getaddrinfo(self.host, self.port, type=socket.SOCK_STREAM)}
        except OSError as e:
            raise Problem("cannot find %s: %s" % (self.host, e))
        for address in found:
            ip = ipaddress.ip_address(address.split("%")[0])
            if not (ip.is_loopback or ip.is_private):
                raise Problem("%s is on the public internet. Run this against a copy on your own machine." % self.host)

    def connect(self, timeout=15):
        kind = http.client.HTTPSConnection if self.https else http.client.HTTPConnection
        return kind(self.host, self.port, timeout=timeout)

    def ask(self, method, path, headers=None, body=None, connection=None):
        own = connection is None
        connection = connection or self.connect()
        try:
            connection.request(method, self.prefix + path, body=body, headers=headers or {})
            reply = connection.getresponse()
            return Answer(reply.status, reply.getheaders(), reply.read().decode("utf-8", "replace"))
        finally:
            if own:
                connection.close()


def read_config(path):
    with open(path, encoding="utf-8") as f:
        config = json.load(f)
    if not isinstance(config, dict) or "base" not in config:
        raise Problem("the config needs a base address")
    return config


def login_request(login, user, password):
    fields = {k: {"$user": user, "$password": password}.get(v, v) for k, v in login["fields"].items()}
    if login.get("form"):
        return {"Content-Type": "application/x-www-form-urlencoded"}, urlencode(fields)
    return {"Content-Type": "application/json"}, json.dumps(fields)


def log_in(site, config):
    """Return the headers each actor sends, and the cookies the site set."""
    sessions, cookies = {}, []
    for name, actor in config.get("actors", {}).items():
        login = config.get("login")
        if not login:
            raise Problem("actors need a login section")
        headers, body = login_request(login, actor["user"], actor["password"])
        reply = site.ask("POST", login["path"], headers, body)
        if reply.status >= 400:
            raise Problem("%s could not log in: %d %s" % (name, reply.status, reply.body[:150]))
        given = {}
        if login.get("token"):
            value = json.loads(reply.body)
            for key in login["token"].split("."):
                value = value[key]
            given["Authorization"] = "Bearer %s" % value
        else:
            jar = reply.all("set-cookie")
            cookies += jar
            if not jar:
                raise Problem("%s logged in but got no cookie. For a token, set login.token" % name)
            given["Cookie"] = "; ".join(c.split(";")[0] for c in jar)
        sessions[name] = given
    return sessions, cookies


def prepared(check, sessions):
    if check.get("as") and check["as"] not in sessions:
        raise Problem("%r uses an unknown actor: %s" % (check.get("name", check["path"]), check["as"]))
    headers = dict(sessions.get(check.get("as"), {}), **check.get("headers", {}))
    body = None
    if "file" in check:  # sent as a browser sends an upload form
        mark, given = "topout%012x" % random.randrange(16 ** 12), check["file"]
        parts = ['--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (mark, k, v) for k, v in check.get("form", {}).items()]
        parts.append('--%s\r\nContent-Disposition: form-data; name="%s"; filename="%s"\r\nContent-Type: %s\r\n\r\n%s\r\n--%s--\r\n' % (
            mark, given["field"], given["name"], given.get("type", "application/octet-stream"), given["content"], mark))
        headers["Content-Type"] = "multipart/form-data; boundary=" + mark
        body = "".join(parts).encode("utf-8")
    elif "json" in check:
        headers.setdefault("Content-Type", "application/json")
        body = json.dumps(check["json"])
    elif "form" in check:
        headers.setdefault("Content-Type", "application/x-www-form-urlencoded")
        body = urlencode(check["form"])
    return check.get("method", "GET").upper(), check["path"], headers, body


# ---------- ways in ----------

def filled(value, saved):
    """Put saved values in place of {name}, anywhere in a step."""
    if isinstance(value, str):
        return re.sub(r"\{(\w+)\}", lambda m: saved.get(m.group(1), m.group()), value)
    if isinstance(value, list):
        return [filled(v, saved) for v in value]
    if isinstance(value, dict):
        return {filled(k, saved): filled(v, saved) for k, v in value.items()}
    return value


def refuses(step):
    return bool(step.get("expect")) and all(400 <= s < 500 for s in step["expect"])


def walk(site, config, chain, sessions):
    """Take the steps of one detour in order. Return what went wrong, or an empty string."""
    sessions, saved = dict(sessions), {"run": "%06x" % random.randrange(16 ** 6)}
    steps = chain.get("steps", [])
    if not any(refuses(s) or s.get("expect_text") or s.get("expect_missing") for s in steps):
        return "no step shows that it stops: expect a refusal, or a warning in expect_text"
    for number, step in enumerate(steps, 1):
        step = filled(step, saved)
        where = "step %d" % number
        if "login" in step:
            who = step["login"]
            headers, body = login_request(config["login"], who["user"], who["password"])
            reply = site.ask("POST", config["login"]["path"], headers, body)
            cookies = reply.all("set-cookie")
            if reply.status < 400 and config["login"].get("token"):
                value = json.loads(reply.body)
                for key in config["login"]["token"].split("."):
                    value = value[key]
                sessions[who["as"]] = {"Authorization": "Bearer %s" % value}
            elif reply.status < 400 and cookies:
                sessions[who["as"]] = {"Cookie": "; ".join(c.split(";")[0] for c in cookies)}
            elif not step.get("expect"):
                return "%s: %s could not log in (%d)" % (where, who["user"], reply.status)
        else:
            if "expect" not in step:
                raise Problem("%r, %s needs expect" % (chain["name"], where))
            reply = site.ask(*prepared(step, sessions))
            fresh = [c.split(";")[0] for c in reply.all("set-cookie")]
            if fresh and "Cookie" in sessions.get(step.get("as"), {}):  # a new session id, as after a password change
                jar = dict(c.split("=", 1) for c in sessions[step["as"]]["Cookie"].split("; ") + fresh if "=" in c)
                sessions[step["as"]] = {"Cookie": "; ".join("%s=%s" % c for c in jar.items())}
        if step.get("expect") and reply.status not in step["expect"]:
            return "%s answered %d, expected %s: %s" % (where, reply.status, step["expect"], reply.body[:120])
        for text in step.get("expect_text", []):
            if text not in reply.body:
                return "%s: the answer lacks %r" % (where, text)
        for text in step.get("expect_missing", []):
            if text in reply.body or text in reply.get("location"):
                return "%s: the answer contains %r" % (where, text)
        for name, pattern in step.get("save", {}).items():
            found = re.search(pattern, reply.body)
            if not found:
                return "%s: nothing to save as %s" % (where, name)
            saved[name] = found.group(1)
    return ""


def uncovered(config):
    """What the table of ways in promises but no check tries."""
    guarded = config.get("guarded")
    if isinstance(guarded, str) and len(guarded) > 10:
        return []
    if not guarded or not isinstance(guarded, list):
        return ["there is no guarded list: name the actions that matter most and the ways in, or give the reason there are none"]
    actors, missing = config.get("actors", {}), []
    roles = {a.get("role") for a in actors.values()}
    if None in roles:
        return ["every actor needs a role"]
    checks, chains = config.get("checks", []), config.get("chains", [])
    ids = set()
    for action in guarded:
        name, may = action["id"], set(action["may"])
        ids.add(name)
        for role in sorted(may - roles):
            missing.append("%s: no actor has the role %s" % (name, role))
        for role in sorted(roles - may):
            if not any(name in c.get("covers", []) and refuses(c) and actors.get(c.get("as"), {}).get("role") == role for c in checks):
                missing.append("%s: no check shows that %s is refused" % (name, role))
        if not action.get("ways"):
            missing.append("%s: no way in is listed" % name)
        for way in action.get("ways", []):
            full = "%s/%s" % (name, way["id"])
            ids.add(full)
            covering = [c for c in checks + chains if full in c.get("covers", [])]
            if way.get("flagged"):
                # It cannot be prevented, so the warning itself has to be seen.
                if not any(c.get("expect_text") or any(s.get("expect_text") for s in c.get("steps", [])) for c in covering):
                    missing.append("%s: flagged, but nothing checks that the warning appears" % full)
            elif not any(refuses(c) or c.get("max_ok") or any(refuses(s) for s in c.get("steps", [])) for c in covering):
                missing.append("%s: no check or chain shows that it is closed" % full)
    for c in checks + chains:
        for name in c.get("covers", []):
            if name.startswith("risk/"):
                if name[5:] not in RISKS:
                    missing.append("%r covers %s, which is not a known risk" % (c.get("name", c.get("path")), name))
            elif name not in ids:
                missing.append("%r covers %s, which is not in the list" % (c.get("name", c.get("path")), name))
    return missing


# ---------- known risks ----------

# Every system is asked about each of these. A check names it in covers as "risk/<id>",
# or the config says in not_here why it cannot happen in this system.
RISKS = {
    "strangers-record": "someone opens or changes a record of another person by its number",
    "extra-field": "a request carries a field it should not, such as role, owner, price or status",
    "hidden-data": "an answer, list, search or export holds fields or records this person may not see",
    "stored-script": "text with HTML in it is saved by one person and runs in the browser of another",
    "step-order": "a step is skipped, repeated or done after the record was closed",
    "bad-amount": "a zero, negative, huge, fractional or non-numeric amount",
    "double-submit": "the same request arrives twice, or many times at once",
    "last-one": "two people take the last item, seat, vote or place at the same moment",
    "disabled-account": "a session goes on after the account was disabled or lost its role",
    "password-change": "old sessions go on after the password was changed or reset",
    "reset-link": "a reset or invitation link is guessed, used twice, used late or sent to another address",
    "upload": "a file of another type, too large, or opened by someone who may not",
    "redirect": "a link on this site sends the visitor to an address someone else chose",
    "server-fetch": "the server opens an address the user typed and reaches the private network",
    "spreadsheet": "an exported cell starts with = + - or @ and runs as a formula",
    "outside-message": "a webhook or payment notice is forged or played again",
    "live-updates": "a live connection sends events of other people, or goes on after logout",
    "flood": "a very large body, page size or number of messages",
}


def unanswered(config):
    """The known risks that no check tries and no reason rules out."""
    reasons = config.get("not_here", {})
    covered = {name for c in config.get("checks", []) + config.get("chains", []) for name in c.get("covers", [])}
    missing = ["%s: %s" % (k, text) for k, text in RISKS.items()
               if "risk/" + k not in covered and len(str(reasons.get(k, ""))) <= 10]
    return missing + ["not_here names %s, which is not a known risk" % k for k in reasons if k not in RISKS]


def ended(site, config):
    """Log in, log out, and use the old session once more. Return what went wrong, or an empty string."""
    login, actors = config["login"], config.get("actors", {})
    out = login.get("logout")
    if isinstance(out, str) and len(out) > 10:
        return ""
    if not isinstance(out, dict) or not out.get("path") or not out.get("page"):
        return 'add "logout": {"path": ..., "page": a page that needs a login} to login, or the reason there is none'
    name = next(iter(actors))
    old = log_in(site, dict(config, actors={name: actors[name]}))[0][name]
    before = site.ask("GET", out["page"], old)
    if not 200 <= before.status < 300:
        return "%s answered %d while logged in" % (out["page"], before.status)
    reply = site.ask(out.get("method", "POST").upper(), out["path"], dict(old, **{"Content-Type": "application/x-www-form-urlencoded"}), "")
    if reply.status >= 400:
        return "logout answered %d" % reply.status
    after = site.ask("GET", out["page"], old)
    return "the old session still opens %s" % out["page"] if 200 <= after.status < 300 else ""


# ---------- attack ----------

HIDDEN = {
    "/.env": r"^\s*[A-Z][A-Z0-9_]*\s*=", "/.git/HEAD": r"^(ref:|[0-9a-f]{40})", "/.git/config": r"\[core\]",
    "/package.json": r'"dependencies"', "/docs/attack.json": r'"actors"', "/docker-compose.yml": r"services:",
}
LEAKS = re.compile(r"\bat [\w.<>]+ \(?[/\w:\\.-]+:\d+|Traceback \(most recent|SQLITE_|SQLSTATE|syntax error at or near|"
                   r"node_modules[/\\]|\.(?:py|go|java|ts)\b.{0,20}\bline \d+", re.I)


def attack(config):
    site = Site(config["base"])
    results = []

    def note(ok, name, detail=""):
        results.append(ok)
        print("%-10s %s%s" % ("HELD" if ok else "BROKEN", name, "" if ok or not detail else "\n           " + detail))

    home = site.ask("GET", config.get("page", "/"))
    if home.status >= 500:
        raise Problem("the first page answers %d" % home.status)
    policy = home.get("content-security-policy")
    note(bool(policy), "Content-Security-Policy is set")
    note("nosniff" in home.get("x-content-type-options").lower(), "X-Content-Type-Options is nosniff")
    note("frame-ancestors" in policy or bool(home.get("x-frame-options")), "Other sites cannot frame the page")
    note(bool(home.get("referrer-policy")), "Referrer-Policy is set")
    for path, sign in HIDDEN.items():
        reply = site.ask("GET", path)
        note(not (reply.status == 200 and re.search(sign, reply.body, re.M)), "%s is not public" % path)

    sessions, cookies = log_in(site, config)
    for cookie in sorted({c.split("=")[0]: c for c in cookies}.values()):
        name, flags = cookie.split("=")[0], cookie.lower()
        if re.search(r"csrf|xsrf|theme|locale|lang", name, re.I):
            continue
        note("httponly" in flags, "Cookie %s is hidden from scripts" % name, "HttpOnly is missing")
        note("samesite=lax" in flags or "samesite=strict" in flags, "Cookie %s stays on this site" % name,
             "SameSite=Lax or Strict is missing")

    checks = config.get("checks", [])
    proven = set()
    for check in checks:
        if "expect" not in check:
            raise Problem("%r needs expect" % check.get("name", check["path"]))
        request = prepared(check, sessions)
        name = check.get("name") or "%s %s" % request[:2]
        times = check.get("parallel", 1)
        if request[0] != "GET" and "Cookie" in request[2] and all(s < 400 for s in check["expect"]):
            # sent first: if this is refused and the real one then works, the origin made the difference
            foreign = site.ask(request[0], request[1], dict(request[2], Origin="https://evil.example", **{"Sec-Fetch-Site": "cross-site"}), request[3])
            note(400 <= foreign.status < 500, "Another site cannot send: %s" % name,
                 "a request from https://evil.example was answered %d" % foreign.status)
        if times > 1:
            gate = threading.Barrier(times)

            def send(_):
                gate.wait()
                return site.ask(*request)
            with concurrent.futures.ThreadPoolExecutor(times) as pool:
                replies = list(pool.map(send, range(times)))
        else:
            replies = [site.ask(*request)]
        wrong = ""
        good = sum(200 <= r.status < 300 for r in replies)
        if "max_ok" in check and good > check["max_ok"]:
            wrong = "%d of %d succeeded, at most %d may" % (good, times, check["max_ok"])
        for reply in replies:
            allowed = list(check["expect"]) + (list(range(200, 300)) if "max_ok" in check else [])
            if reply.status not in allowed:
                wrong = wrong or "answered %d, expected %s: %s" % (reply.status, check["expect"], reply.body[:120])
            for text in check.get("expect_missing", []):
                if text in reply.body or text in reply.get("location"):
                    wrong = wrong or "the answer contains %r" % text
            for text in check.get("expect_text", []):
                if text not in reply.body:
                    wrong = wrong or "the answer lacks %r" % text
            if reply.status >= 400 and LEAKS.search(reply.body):
                wrong = wrong or "the error shows internal details: %s" % LEAKS.search(reply.body).group()[:80]
        if good and any(200 <= s < 300 for s in check["expect"]):
            proven.add(check.get("as"))
        note(not wrong, name, wrong)

        if check.get("as") and "Cookie" in request[2] and request[0] == "GET":
            foreign = site.ask("GET", request[1], dict(request[2], Origin="https://evil.example"))
            open_to = foreign.get("access-control-allow-origin")
            if open_to in ("https://evil.example", "null") and "true" in foreign.get("access-control-allow-credentials"):
                note(False, "%s is closed to foreign sites" % request[1], "it lets https://evil.example read the answer")

    for chain in config.get("chains", []):
        wrong = walk(site, config, chain, sessions)
        note(not wrong, "Detour: %s" % chain["name"], wrong)
    for gap in uncovered(config):
        note(False, "Ways in: %s" % gap)
    for gap in unanswered(config):
        note(False, "Not tried: %s" % gap)

    login = config.get("login")
    if login:
        if sessions:
            wrong = ended(site, config)
            note(not wrong, "Logout ends the session on the server", wrong)
        reply = site.ask("POST", login["path"], {"Content-Type": "application/json"}, '{"broken":')
        note(reply.status < 500 and not LEAKS.search(reply.body), "Broken JSON gets a calm answer",
             "answered %d: %s" % (reply.status, reply.body[:120]))
        limited = None
        for i in range(1, 41):  # last, because it may lock this address out for a while
            reply = site.ask("POST", login["path"], *login_request(login, "nobody@example.com", "wrong-%d" % i))
            if reply.status == 429:
                limited = i
                break
        note(limited is not None, "Wrong passwords are limited" + (" after %d tries" % limited if limited else ""),
             "40 wrong passwords in a row were accepted for checking")

    unproven = [a for a in sessions if a not in proven]
    for actor in unproven:
        note(False, "%s can do something" % actor, "add a check that must succeed, or a broken login looks safe")
    print("\n%d checks, %d broken. This covers only what was tried, not a way in that nobody listed." % (len(results), results.count(False)))
    if not checks:
        print("There are no checks of your own yet, so permissions and business rules were NOT tested.")
        return 1
    return 1 if False in results else 0


# ---------- load ----------

def memory_mb(pid):
    try:
        if sys.platform == "win32":
            out = subprocess.run(["tasklist", "/FI", "PID eq %d" % pid, "/FO", "CSV", "/NH"],
                                 stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode("ascii", "ignore")
            cells = re.findall(r'"([^"]*)"', out)
            return int(re.sub(r"\D", "", cells[4])) / 1024 if len(cells) > 4 else None
        out = subprocess.run(["ps", "-o", "rss=", "-p", str(pid)], stdout=subprocess.PIPE).stdout
        return int(out) / 1024 if out.strip() else None
    except (OSError, ValueError):
        return None


def load(config, users, seconds, pause, limit_ms, pid):
    site = Site(config["base"])
    routes = config.get("load")
    if not routes:
        raise Problem("the config needs a load list")
    sessions = log_in(site, config)[0] if any(r.get("as") for r in routes) else {}
    requests = [prepared(r, sessions) for r in routes]
    weights = [r.get("weight", 1) for r in routes]
    start = time.monotonic()
    warm, end = start + min(5, seconds / 4), start + seconds
    lock, samples, errors, memory = threading.Lock(), [], {}, []

    def person(number):
        dice = random.Random(number)
        time.sleep(dice.random() * (warm - start))
        connection, mine, bad = site.connect(), [], {}
        while time.monotonic() < end:
            request = dice.choices(requests, weights)[0]
            began = time.monotonic()
            try:
                status = site.ask(*request, connection=connection).status
                problem = "%s %d" % (request[1], status) if status >= 400 else None
            except (OSError, http.client.HTTPException) as e:
                connection.close()
                connection, problem = site.connect(), type(e).__name__
            if began >= warm:
                mine.append((time.monotonic() - began) * 1000)
                if problem:
                    bad[problem] = bad.get(problem, 0) + 1
            time.sleep(max(0, min(dice.uniform(0.5, 1.5) * pause, end - time.monotonic())))
        connection.close()
        with lock:
            samples.extend(mine)
            for key, count in bad.items():
                errors[key] = errors.get(key, 0) + count

    threads = [threading.Thread(target=person, args=(i,), daemon=True) for i in range(users)]
    for thread in threads:
        thread.start()
    while any(t.is_alive() for t in threads):
        if pid:
            memory.append(memory_mb(pid))
        time.sleep(1)
    if not samples:
        raise Problem("no request finished")
    samples.sort()

    def at(share):
        return samples[min(len(samples) - 1, int(len(samples) * share))]
    failed = sum(errors.values())
    print("People at once:       %d, each asking about every %.1f s" % (users, pause))
    print("Requests per second:  %.0f" % (len(samples) / (end - warm)))
    print("Half finish within:   %.0f ms" % at(0.5))
    print("95 of 100 within:     %.0f ms" % at(0.95))
    print("99 of 100 within:     %.0f ms" % at(0.99))
    print("Errors:               %d of %d" % (failed, len(samples)))
    for key, count in sorted(errors.items(), key=lambda e: -e[1])[:5]:
        print("                      %d x %s" % (count, key))
    seen = [m for m in memory if m]
    if seen:
        print("Highest memory:       %.0f MB (process %d only)" % (max(seen), pid))
    elif pid:
        print("Highest memory:       not measured, process %d was not found" % pid)
    ok = at(0.95) <= limit_ms and failed <= len(samples) * 0.01
    print("%s. Limit: 95 of 100 within %d ms, at most 1%% errors. The load came from the same machine or network,\n"
          "so a real server will give other numbers." % ("HELD" if ok else "BROKEN", limit_ms))
    return 0 if ok else 1


# ---------- look ----------

SOURCES = (".css", ".scss", ".html", ".htm", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro", ".ejs", ".hbs", ".svg")
SKIP = {"node_modules", ".git", ".next", "dist", "build", "out", "vendor", "coverage", ".venv", "tests", "test"}
SIGNS = [
    ("gradient in text", r"background-clip:\s*text|bg-clip-text"),
    ("violet or purple gradient", r"(?:from|via|to)-(?:purple|violet|indigo|fuchsia)-\d|gradient\([^;]*(?:purple|violet|#8b5cf6|#7c3aed|#a855f7|#6366f1|#667eea|#764ba2)"),
    ("coloured glow", r"shadow-(?:purple|violet|indigo|blue|cyan|pink)-|shadow-\[0_0_"),
    ("emoji in the interface", r"[\U0001F300-\U0001FAFF\u2728\u26A1\u2B50\u2705\u274C]"),
    ("everything animates", r"transition:\s*all\b|\btransition-all\b"),
    ("pulsing decoration", r"\banimate-(?:pulse|ping|bounce)\b"),
    ("cards that grow on hover", r"hover:scale-1"),
    ("wide capital labels", r"\buppercase\b[^\"'`]*\btracking-wide|\btracking-wide[^\"'`]*\buppercase\b"),
    ("hype words", r"(?i)\b(?:supercharge|seamless(?:ly)?|revolutioni[sz]e|game-chang\w+|unleash|elevate your|next-level)\b"),
    ("placeholder text", r"(?i)lorem ipsum|\bjohn doe\b|your company"),
]
RTL_SIGNS = [
    ("left or right fixed in a right-to-left page", r"(?:margin|padding|border)-(?:left|right)\s*:|text-align:\s*(?:left|right)|(?<![\w-])(?:ml|mr|pl|pr)-\d|\btext-(?:left|right)\b"),
    ("letter spacing on Arabic", r"letter-spacing:\s*-?(?!0(?:px|em|rem)?\s*[;}])[\d.]+|(?<![\w-])tracking-(?!normal)\w+"),
]


def look(folder):
    if not os.path.isdir(folder):
        raise Problem("%s is not a folder" % folder)
    files = []
    for where, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in names:
            if name.lower().endswith(SOURCES) and ".min." not in name:
                path = os.path.join(where, name)
                with open(path, encoding="utf-8", errors="replace") as f:
                    files.append((os.path.relpath(path, folder).replace(os.sep, "/"), f.read()))
    if not files:
        raise Problem("no frontend files in %s" % folder)
    text = "\n".join(t for _, t in files)
    signs = list(SIGNS)
    if re.search(r"dir=[\"'{]*rtl|direction:\s*rtl|[\u0621-\u064a]{3,}", text):
        signs += RTL_SIGNS
    found = 0
    for name, pattern in signs:
        places = [(path, content.count("\n", 0, m.start()) + 1, m.group().strip()[:60])
                  for path, content in files for m in re.finditer(pattern, content)]
        if places:
            found += 1
            print("FOUND  %s, %d time(s)" % (name, len(places)))
            for place in places[:4]:
                print("       %s:%d  %s" % place)
    if re.search(r"transition|animation|@keyframes|requestAnimationFrame", text) \
            and not re.search(r"prefers-reduced-motion|motion-reduce|motion-safe", text):
        found += 1
        print("FOUND  motion without a prefers-reduced-motion rule")
    if re.search(r"outline:\s*(?:none|0)\b|\boutline-none\b", text) and not re.search(r"focus-visible|focus:ring|:focus\b", text):
        found += 1
        print("FOUND  keyboard focus was hidden")
    print("%d files read, %d kind(s) of sign found. This does not say whether the design is good. Look at the screens."
          % (len(files), found))
    return 1 if found else 0


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("attack").add_argument("config")
    p = sub.add_parser("load")
    p.add_argument("config")
    p.add_argument("--users", type=int, required=True)
    p.add_argument("--seconds", type=int, default=30)
    p.add_argument("--pause", type=float, default=5, help="seconds between two requests of one person")
    p.add_argument("--limit", type=int, default=500, help="milliseconds for 95 of 100 requests")
    p.add_argument("--pid", type=int, help="process id of the server, to measure its memory")
    sub.add_parser("look").add_argument("folder")
    args = parser.parse_args()
    try:
        if args.cmd == "attack":
            return attack(read_config(args.config))
        if args.cmd == "load":
            return load(read_config(args.config), args.users, args.seconds, args.pause, args.limit, args.pid)
        return look(args.folder)
    except (Problem, OSError, http.client.HTTPException, ValueError, KeyError) as e:
        print("prove: could not run: %s: %s" % (type(e).__name__, e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
