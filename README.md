# Topout

**Say what system you want. Your coding agent asks first, then builds it, attacks it and hands it over running.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [العربية](README.ar.md)

```text
you    Build me a system for our computer engineering department.

agent  Eight short questions first. "Yes to all" works.
       1. Who uses it, and what may each of them do?
       2. How many people at the same moment, on the busiest day?
       3. How is each grade worked out, and who may change the rules?
       ...
```

In building, topping out is the day the last beam goes on.

## One real build

I gave Claude Sonnet that sentence, in Iraqi Arabic, and answered its questions. This is what it built.

![Grades screen of the department system, in English](assets/grades.png)

<img src="assets/attendance-ar.png" alt="A student's attendance on a phone, in Arabic, drawn as a digital signal" width="260">

It drew each student's attendance as a logic signal, high for present and low for absent, because the system is for computer engineers.

| | |
|---|---|
| Time for the build | 19 minutes |
| Cost at API prices | $2.52, questions included |
| Hostile requests, run by me afterwards | 114 tried, 0 got through |
| 200 people at once, on my own computer | 0 errors, 95 of 100 requests within 16 ms |

**What it got wrong:** it guessed how grades are split, 50 and 50. Ours are 40, 10 and 50. I corrected that afterwards, in a second session without the skill, and widened a table that was cut off. The screens, the 114 requests and the load numbers are from after that. The skill now asks for such rules before it builds. **What 114 requests missed:** the coordinator may not enter grades, but could create a teacher account, see its password, give it a course and enter grades as that teacher. Each step was allowed. It is closed now, and the skill lists such detours before it writes any code. I checked that planning step on two new systems, a payroll and a pharmacy, and both plans closed this route.

The skill's steps for putting the system on a Linux server have not been tried.

The names in the pictures are invented.

## A second build, with this version

A site for class representatives: lectures, timetables, summaries, questions, polls, announcements and results. Same model, 15 minutes, $2.09 with the questions. This time it asked how results are worked out before it built anything, and wrote the ways in to the four most sensitive actions into its attack plan. I read the permission code and ran 56 checks: nobody reached a page or action that is not theirs. With 300 people at once on my computer there were 0 errors, and 95 of 100 requests finished within 63 ms.

**What it got wrong:** the department representative can take back a published result, change a mark and publish again. That is allowed, but the log kept only the number of rows saved, not the old mark. I fixed it by hand, and the skill now asks for the old and the new value and for a check that shows them. That last rule has not been through a build yet.

These are two builds with one model.

## Install

Needs Python 3.8 or newer for the checks.

**Claude Code**

```text
/plugin marketplace add smhndz/topout
/plugin install topout@topout
```

**Codex and other agents** (not tested in Codex yet)

```bash
npx skills add smhndz/topout
```

Then write what you want: "build me a clinic booking system".

## What it does

1. **Asks** one round of questions: people, load, scope, money, rules, budget, look.
2. **Decides** the language, database and architecture from your answers, and writes down why. It takes the smallest setup that carries your numbers.
3. **Designs** a name style, colors and a logo before any screen, and avoids the usual generated look.
4. **Builds** in slices, with tests for the rules of your business. Before the first access check it lists every indirect way to the actions that matter most, and what closes each one, and the attack script fails until each of them has a check.
5. **Proves** it: sends hostile requests, puts it under load, looks at the screens, and has a second agent review the code.
6. **Hands over** a report: how to run it, what was tested, which server to rent, how to back up, and what is not finished.
7. **Explains** the system in its own README: the architecture with diagrams, one request followed step by step, the data, the rules, and where each part lives in the code.

## Good to know

- "0 got through" covers only what was tried. It is not a security certificate. Have someone review a system that handles money or medical data.
- The attack and load script only accepts addresses on your own computer or private network.
- It builds new systems. It is not for small changes to existing code.
- The logo is a starting point. Nobody has checked it against registered trademarks.

## Credits and license

The design rules build on ideas from unslop, frontend-design, MotionSites and claude-seo. Details are in [CREDITS.md](CREDITS.md). Licensed under [MIT](LICENSE).
