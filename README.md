<h1 align="center"><img src="assets/cover.png" alt="Night cover: the word TOPOUT as a steel building, and a crane lowers the last beam with a small tree on it"></h1>

<p align="center"><b>Say what system you want. Your coding agent asks first, agrees a plan with you, then builds it, attacks it and hands it over running.</b></p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/works_in-Claude_Code_%7C_Codex_%7C_Antigravity_%7C_Copilot_%7C_OpenCode_%7C_Pi-d97757" alt="Works in Claude Code, Codex, Antigravity, Copilot, OpenCode and Pi"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f6feb" alt="License: MIT"></a>
</p>

<p align="center"><a href="#install">Install</a> · <a href="#what-it-does">What it does</a> · <a href="#one-real-build">One real build</a> · <a href="#what-it-checks">What it checks</a> · <a href="README.ar.md">العربية</a></p>

```text
you    Build me a system for our computer engineering department.

agent  Six short questions first, to choose the architecture. "Yes to all" works.
       1. Who uses it, and what may each of them do?
       2. How many people at the same moment, on the busiest day?
       ...

agent  Now how each part works.
       1. How is each grade worked out, and who may change the rules?
       2. A mistake is found after the results are out. Who may correct it?
       ...

agent  Here is the full plan. Is this what we follow, or what should change?
```

In building, topping out is the day the last beam goes on.

## Install

Needs Python 3.8 or newer for the checks. Searching for new skills also needs Node; without it, topout uses only the skills you have.

**Claude Code**

```text
/plugin marketplace add smhndz/topout
/plugin install topout@topout
```

**Codex**

```bash
codex plugin marketplace add smhndz/topout
codex plugin add topout@topout
```

**Cursor**

```bash
git clone https://github.com/smhndz/topout "$HOME/.cursor/plugins/local/topout"
```

Then reload the window.

**Antigravity CLI**

```bash
agy plugin install https://github.com/smhndz/topout
```

**GitHub Copilot CLI**

```bash
copilot plugin marketplace add smhndz/topout
copilot plugin install topout@topout
```

**OpenCode 2**

```bash
opencode plugin add github:smhndz/topout
```

**OpenCode 1**  
In `opencode.json`:

```json
{ "plugin": ["topout@git+https://github.com/smhndz/topout.git"] }
```

**Pi**

```bash
pi install git:github.com/smhndz/topout
```

**Gemini CLI**

```bash
gemini extensions install https://github.com/smhndz/topout
```

**Windsurf, Kimi Code and others**

```bash
npx skills add smhndz/topout
```

Then write what you want: "build me a clinic booking system".

I have only built a whole system in Claude Code. In Codex, Copilot CLI, Antigravity CLI, OpenCode, Pi and Gemini CLI I checked, on Windows, that it installs and that the agent is offered the skill. Cursor and the others are not tried yet.

## What it does

1. **Asks** one short round about people, load, scope, money and budget, and chooses the language, database and architecture from your answers. It takes the smallest setup that carries your numbers.
2. **Asks again**, about how each part works: the steps, the formulas, the limits, and what happens when something goes wrong.
3. **Finds skills** for the hard parts of this project, such as card payments, screens or the server. It searches GitHub and [skills.sh](https://skills.sh), starts with the makers of each thing, reads the candidates and suggests the best one for each job.
4. **Plans:** writes the whole system down in plain words, including the skills it wants to use and what it decided for you. It writes no code and installs nothing until you agree. After that it installs those skills and uses each one for its part.
5. **Designs** a name style, colors and a logo before any screen, and avoids the usual generated look.
6. **Builds** in slices, with tests for the rules of your business. Each role gets its own menu and first page, and sees only the part it looks after.
7. **Proves** it: sends hostile requests, puts it under load, looks at the screens, has a second agent review the code, and goes through the plan line by line.
8. **Hands over** a report: how to run it, what was tested, which server to rent, how to back up, and what is not finished.
9. **Explains** the system in its own README: the architecture with diagrams, one request followed step by step, the data, the rules, and where each part lives in the code.

## One real build

I gave Claude Sonnet that sentence, in Iraqi Arabic, and answered its questions. This is what it built, with an earlier version that asked one round and did not wait on a plan.

![Grades screen of the department system, in English](assets/grades.png)

<img src="assets/attendance-ar.png" alt="A student's attendance on a phone, in Arabic, drawn as a digital signal" width="260">

It drew each student's attendance as a logic signal, high for present and low for absent, because the system is for computer engineers.

| | |
|---|---|
| Time for the build | 19 minutes |
| Cost at API prices | $2.52, questions included |
| Hostile requests, run by me afterwards | 114 tried, 0 got through |
| 200 people at once, on my own computer | 0 errors, 95 of 100 requests within 16 ms |

The screens and numbers are from after I corrected some of its work by hand. The 114 requests missed something: I later found an indirect way for one role to use another role's power. It is closed, and the skill now looks for such ways.

The skill's steps for putting the system on a Linux server have not been tried.

The names in the pictures are invented.

A second build, a content and results site, took 15 minutes and $2.09. It also needed corrections afterwards: permissions that were too coarse, and one menu for every role. What I learned from both builds is now in the rules and in the checks.

A third build, a booking site for a photo studio, was the first to ask about the details, wait for a yes to the plan and install a skill, the one Stripe publishes. After the yes it took 21 minutes and $2.47. Payments ran against a stand-in, not against Stripe itself. The search on GitHub for every job was added after that and has been tried up to the plan, not in a complete build.

All three builds used one model.

## What it checks

The attack script will not pass until each of these has a check, or a written reason why it cannot happen in this system:

- someone else's records, hidden fields in lists and exports, extra fields in a request
- stored scripts, uploads, redirects, addresses the server opens, formulas in exported sheets
- double submits, the last item sold twice, skipped steps, bad amounts, very large requests
- sessions after logout, a disabled account or a new password, and reset links
- forged payment messages, and live updates that reach the wrong person
- the indirect ways to the actions that matter most, such as creating an account that may do what yours may not

It also tries headers, cookies, exposed files, requests from other sites and repeated wrong passwords by itself.

## Good to know

- "0 got through" covers only what was tried. It is not a security certificate. Have someone review a system that handles money or medical data.
- The attack and load script only accepts addresses on your own computer or private network.
- New skills go into the project folder, not into your whole computer, and only the ones named in the plan. They are written by other people and run with your agent's permissions. topout reads them and their safety check first, which lowers the risk but does not remove it.
- The search words go to GitHub and skills.sh. topout is told to search for the technology and leave out your name and business.
- It builds new systems. It is not for small changes to existing code.
- The logo is a starting point. Nobody has checked it against registered trademarks.

## From the same set

<table>
  <tr>
    <td align="center" width="25%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>Keeps the limits you state</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhide"><img src="https://raw.githubusercontent.com/smhndz/unhide/main/assets/cover.png" alt="unhide"></a><br><b>unhide</b><br>Stops hidden errors</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unrush"><img src="https://raw.githubusercontent.com/smhndz/unrush/main/assets/cover.png" alt="unrush"></a><br><b>unrush</b><br>Answers before it edits</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhand"><img src="https://raw.githubusercontent.com/smhndz/unhand/main/assets/cover.png" alt="unhand"></a><br><b>unhand</b><br>Writes in your handwriting</td>
  </tr>
</table>

If topout saved you some trouble, a star helps other people find it.

## Credits and license

The design rules build on ideas from unslop, frontend-design, MotionSites and claude-seo. Details are in [CREDITS.md](CREDITS.md). Licensed under [MIT](LICENSE).
