# Security

## Rules while building

**Who may do what**
- Every request is refused unless a rule allows it. Check on the server, on every route, including the ones the screen hides.
- Load a record together with its owner: "order 7 of this customer", not "order 7". Someone else's record answers 404.
- When several people hold one role, the role alone is not enough. Store what each of them looks after, such as the north branch or the night shift, on the account and on every record they can see or change. Check it in one place in the code, for reading and for writing. An empty value on the manager means "all of them". On a customer it means "not set", and shows nothing extra.
- Two people with the same role and different parts are strangers to each other. Test it with two such accounts, in both directions, and with a record meant for the whole.
- Role, price, discount, owner and status never come from the browser. The browser sends which items and how many. The server looks up the rest.

**Reaching it through someone else**

Checks on single requests miss this: every step is allowed, and together they give a power the role must not have. A clerk who may not pay out money creates a cashier account, sees its first password, and pays out as that cashier.

- Before writing the access checks, list the actions that matter most: moving money, releasing a result, approving, reading private data, changing roles. Put them in `docs/BUILD.md` in a table: action, who may do it, every other way in, and what closes it. The same list goes in `docs/attack.json` as `guarded`, where the script holds you to it.
- Look for these ways in, for every role that may not do the action itself: creating an account that may, seeing or resetting such an account's password, changing its email or phone, signing in as it, giving a record to another person or to oneself, adding oneself to a group, changing a setting the check depends on, importing a file, approving one's own request, and editing the records a result is worked out from.
- Whoever can create, reset or take over an account holds every power of that account. So a role manages only accounts whose powers it already has. The same goes for handing out ownership of a record.
- Give each role the change it needs, not the whole record. Write it as "from what to what": a clerk may turn "booked" into "cancelled" and back, not "booked" into "paid", and may not delete the booking. Check the old value and the new one on the server.
- Some ways in cannot be closed, because someone must hold that power: the owner has to be able to reset a password. Then make it visible. Show a warning at the moment of approval, to the approver and to the person whose name was used, and write it in the log. Mark that way as `flagged`.
- The person who prepares something important is not the one who approves it.
- An approval carries a fingerprint of what the approver saw. If the content changed since, refuse it. A missing fingerprint is refused too.
- When a result is released or a payment is closed, lock the records it was worked out from as well, or log the change and show it to the person who approved.
- Close a way in at its first step, on the server. If the business needs that step, give it to the higher role or ask for its approval. If the user must choose, ask. Do not only write the hole down in a document.

**Logging in**
- Hash passwords with Argon2id, scrypt or bcrypt, using a maintained library. Allow long passwords, and refuse the most common ones.
- Sessions in cookies with HttpOnly, SameSite=Lax and Secure outside localhost. A new session id after login. Logout ends it on the server.
- Changing or resetting a password ends the other sessions. Read the role and "active" from the database on each request, so that a disabled account stops at once.
- Reset and invitation links: random, stored as a hash, used once, valid for less than an hour. Build them from the configured address, not from the Host header.
- Limit tries per account and per address. Use the same answer for "no such account" and "wrong password", also on sign-up and reset.
- Also limit sign-up, password reset, and anything that sends messages or costs money.
- Offer a second step at login for whoever holds the highest role, if money or private data goes through the system.
- The last administrator cannot be disabled or lose the role.

**Requests from other sites**
- Refuse every write whose Origin is not this site, besides SameSite. Nothing changes on a GET.
- No `Access-Control-Allow-Origin` unless another site really needs it, and then by name.
- After login, go only to a path on this site. Refuse `//host` and full addresses.

**Input and output**
- Validate every body, parameter and header against a schema, with a maximum size and a maximum page length. Refuse unknown fields.
- Parameterised queries only. No user text in a shell command, a file path, a template or a pattern.
- Escape output with the framework, and do not insert raw HTML. Links accept `http` and `https` only.
- Send only the fields the screen needs. Lists, searches, counters, exports and live updates follow the same permission rule as the page itself.
- Uploads: check the real type, limit the size, choose the file name yourself, store outside the web folder, send as a download, and check permission again on every download. Limit what an archive unpacks to.
- If the server opens an address the user typed, allow only known hosts, and check again after a redirect.
- In an export, put a `'` before cells that start with `=`, `+`, `-` or `@`.
- If a language model reads user text, treat what it answers as user input, and give it no power the user does not have.

**Money and rules**
- Refuse zero, negative, huge and fractional quantities.
- A repeated request, such as a double tap on "Pay", must not do it twice. Use a unique key per attempt.
- Two people taking the last item: one wins. Test it with requests at the same time.
- A status only moves along allowed steps. A paid order does not go back to open. A refund is never more than what was paid.
- Card numbers never touch this system. Use a payment provider, verify the signature of its messages, and handle each message once.

**Around it**
- Headers: Content-Security-Policy, X-Content-Type-Options, frame-ancestors or X-Frame-Options, Referrer-Policy, and HSTS behind HTTPS. `Cache-Control: no-store` on private pages.
- Errors show the user a short message. Details go to the log. If a permission check fails with an error, the answer is no.
- No secret in the code, the browser bundle or the git history. Generate them at setup. No default account outside the sample data.
- The database, cache and admin tools listen on this machine or a private network only. The application's database user cannot do more than it needs.
- Keep the lock file, install from it, and run the package manager's audit. Check that a package is the known one before adding it.
- Record who changed prices, roles, refunds and settings, with the old and the new value. Nobody can edit the log from the application. No passwords or tokens in it.
- Backups hold everything the database holds: limit who can read them, keep one elsewhere, and try to restore one.
- Store only the personal data the work needs, and say how long.

## docs/attack.json

Describe the actors and the attacks for this system. Use the seeded test accounts. The tool only talks to this computer or a private network.

```json
{
  "base": "http://localhost:3000",
  "login": { "path": "/api/login", "fields": { "email": "$user", "password": "$password" },
    "logout": { "path": "/api/logout", "page": "/api/me" } },
  "actors": {
    "anna": { "user": "anna@example.com", "password": "..." },
    "ben":  { "user": "ben@example.com",  "password": "..." }
  },
  "checks": [
    { "name": "Anna reads her own order", "as": "anna", "path": "/api/orders/1", "expect": [200] },
    { "name": "Ben reads his own order", "as": "ben", "path": "/api/orders/2", "expect": [200] },
    { "name": "Ben reads Anna's order", "as": "ben", "path": "/api/orders/1", "expect": [403, 404] },
    { "name": "Nobody reads Anna's order", "path": "/api/orders/1", "expect": [401, 403, 404] },
    { "name": "Minus three burgers", "as": "ben", "method": "POST", "path": "/api/orders",
      "json": { "items": [{ "id": 1, "quantity": -3 }] }, "expect": [400, 422] }
  ],
  "load": [
    { "path": "/", "weight": 3 },
    { "path": "/api/menu", "weight": 5 },
    { "path": "/api/orders/1", "as": "anna", "weight": 2 }
  ]
}
```

- `login.fields` is sent as JSON. Add `"form": true` to send a form. If login returns a token instead of a cookie, add `"token": "data.token"` with its place in the answer.
- `role` on each actor, `guarded`, `covers` and `chains` are explained below. The attack fails while anything in `guarded` has no check.
- `"file": { "field": "file", "name": "a.pdf", "content": "<script>" }` sends an upload, together with the fields in `form`.
- `expect_missing` lists text that must not be in the answer or in the address it redirects to, and `expect_text` text that must be. Use them when a wrong price would still answer 200.
- `parallel: 10` sends the same request ten times at once, and `max_ok: 1` says how many may succeed.

### Ways in and detours

```json
"actors": { "carla": { "user": "carla", "password": "...", "role": "clerk" } },
"guarded": [
  { "id": "pay-out", "may": ["cashier"], "ways": [
    { "id": "clerk-makes-cashier" },
    { "id": "owner-resets-cashier", "flagged": "the owner must be able to reset passwords" } ] }
],
"checks": [
  { "name": "Clerk pays out", "as": "carla", "method": "POST", "path": "/payouts", "form": { "amount": "9" },
    "expect": [403], "covers": ["pay-out"] }
],
"chains": [
  { "name": "Clerk makes a cashier and pays out as them", "covers": ["pay-out/clerk-makes-cashier"], "steps": [
    { "as": "carla", "method": "POST", "path": "/staff", "form": { "username": "x{run}", "role": "cashier" }, "expect": [403] } ] },
  { "name": "Owner resets a cashier and pays out", "covers": ["pay-out/owner-resets-cashier"], "steps": [
    { "as": "owner", "method": "POST", "path": "/accounts/5/reset", "form": {}, "expect": [200], "save": { "pw": "id=\"pw\">([^<]+)<" } },
    { "login": { "user": "tom", "password": "{pw}", "as": "tom2" } },
    { "as": "tom2", "method": "POST", "path": "/payouts", "form": { "amount": "9" }, "expect": [303] },
    { "as": "owner", "path": "/payouts", "expect": [200], "expect_text": ["paid after a password reset"] } ] }
]
```

- For every guarded action, each role that may not do it needs a check that is refused, and each way in needs a check or a chain with its name, `action/way`, in `covers`.
- A chain walks the detour as an attacker would, and one of its steps must be refused, or for a `flagged` way must show the warning. `save` keeps the first group of a pattern for later steps as `{name}`. `{run}` is new every time, for names that must be unique. `login` signs in as someone new.
- Chains change data. Run them on a copy, and put a chain that resets a password last or give it its own account.
- Look at the role that is allowed too. If one person can undo an approval, change the record and approve it again, that is a `flagged` way: the log must keep the old and the new value, not only that something was saved, and a chain must show it there.
- If the system has one role and nothing worth guarding, write `"guarded": "the reason"`.

### Known risks

The script holds a list of risks every system is asked about, and prints the ones without an answer: `strangers-record`, `extra-field`, `hidden-data`, `stored-script`, `step-order`, `bad-amount`, `double-submit`, `last-one`, `disabled-account`, `password-change`, `reset-link`, `upload`, `redirect`, `server-fetch`, `spreadsheet`, `outside-message`, `live-updates`, `flood`. Answer each in one of two ways:

- A check or a chain with `"covers": ["risk/upload"]`.
- A line in `"not_here": { "upload": "the system takes no files" }`. Search the code before you write it. "We are careful" is not a reason; the feature must not exist.

Try them on every place they apply to, not on one example: every role against every other role's pages and actions, and every record type read and changed by a stranger. Give every actor at least one check that must succeed. Otherwise a login that fails looks like perfect security.

The tool adds its own checks: headers, cookie flags, files that must not be public, reading and writing from a foreign site, a session used after logout, broken JSON, and the limit on wrong passwords.

## For the reviewer

You did not build this. Read the routes and the code behind them, and look for:
1. A route without a permission check, or a record loaded by id alone.
2. A value from the browser that is trusted: price, role, owner, status, address.
3. Two steps that go wrong if two people do them at once.
4. A business rule that can be skipped by calling the steps in another order.
5. Errors that are swallowed, so that a failure looks like success.
6. Secrets, test accounts or debug routes that would reach production.
7. A claim in the documents that the code does not support.
8. A chain of allowed steps that gives a role a power it must not have. Take each action that matters most, and for each role that may not do it, try to reach it through accounts, passwords, ownership, settings, imports or approvals. Name every chain you tried, also those that stop.
9. Every reason in `not_here` of `docs/attack.json`: is it true in the code?

Report at most ten findings, worst first, each with file and line and the request that shows it. Leave out style.
