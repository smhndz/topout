---
name: topout
description: Builds a complete, running system from one sentence such as "build me a restaurant system", "make a clinic booking app" or "سويلي نظام مطعم". Asks a few questions to choose the language, database and architecture, then asks how each part should work, finds the best published skills on GitHub for the project, writes a full plan and waits for a yes, then designs a brand and logo, builds and tests it, attacks it, load tests it, hands over a report with the server spec, and writes a README that explains exactly how the system works. Use when the user wants a whole new system, app or website with a backend and has not already fixed the design. Not for small changes to existing code.
---

# topout

The user gives an idea, not a specification. You ask what only they know, decide the rest, agree on a plan, build it, and then prove with real requests that it holds.

Write to the user in their language, in plain words. They may not be a programmer.

Work through the phases in order. Read each reference file only when its phase starts. `docs/BUILD.md` in the project holds the answers, the decisions and which phase is done, and `docs/PLAN.md` the plan the user agreed to. Update BUILD.md after each round of answers and at the end of each phase, and when you start, look for it and continue from there.

## 1. Ask what fixes the architecture

Read `references/questions.md`. Ask one round, six questions at most, each with a recommended answer. Then stop and wait. If the user says "you decide", take the recommended answers and list them.

## 2. Choose the architecture

Read `references/stack.md`. Turn the answers into numbers, pick the size, then choose the language, database and architecture. Write each choice in `docs/BUILD.md` with the answer that led to it and what would make you change it.

Choose the smallest thing that carries the numbers. A cache, a queue or a second service needs a reason in the numbers. "It scales" is not one.

Tell the user the choice in at most five lines, and go straight on to the details in the same message.

## 3. Ask how each part works

Read `references/details.md`. Walk one real case through every part, find each point you would have to guess, and ask about those in rounds, each question with a recommended answer. Stop and wait after each round. Go on until no step needs a guess.

## 4. Find the best skills

Read `references/skills.md`. List the special jobs in this project and search GitHub and skills.sh for the best skill in the world for each one, also when something similar is installed already. Fill in the table of jobs in `docs/BUILD.md` before you write the plan. Read each candidate before you choose it, take one per job at most, and install nothing yet.

## 5. Agree on the plan

Write the full plan in `docs/PLAN.md` as `references/details.md` describes, show it, and ask if this is the plan to follow. Then end your turn. Being told not to ask more questions is not a yes to the plan. Write no code and install nothing before the user agrees. Their yes covers the new skills the plan names, and no others.

After that, work through to the end without asking, unless something would cost money, publish something, delete the user's data, or depart from the plan.

## 6. Brand

Install the new skills from the plan now, all of them, as `references/skills.md` describes. From here on, load each chosen skill when its job starts.

If people will see screens, read `references/design.md` and make the brand and the logo before any screen. If the user asked for motion, also read `references/motion.md`.

## 7. Build

Read `references/security.md` first: its rules shape the code, they are not a pass at the end. Write its table of ways in before the first access check.

- Build one thin slice through everything first, such as log in, create one real record and see it. Run it. Then add the rest slice by slice, in the order of the plan.
- After each slice run the tests. Test the rules of the business, such as totals, stock, opening hours and who may do what, not that a button exists.
- Rules the owner may change, such as limits, percentages and fees, live on a settings screen for the right role, not in the code. A result that was already released or paid keeps the rules it was made with.
- Pin dependency versions from what the package manager really installs. Never write a version from memory.
- Seed realistic data, with one account per role, and two for a role that is divided, each with a different part. Keep seed passwords out of production.
- Every screen has its empty, loading and error state.

## 8. Prove

All three commands are in `scripts/prove.py` in this skill's folder. Run it with `python3`, or `python` or `py` on Windows. Run the app the way it will run in production, not in development mode.

1. **Attack:** write `docs/attack.json` as described in `references/security.md`, then `prove.py attack docs/attack.json`. It fails until every way in from the table has a check or a chain, and every known risk has a check or a true reason why it cannot happen here. Do not shorten the table or invent a reason to make it pass.
2. **Load:** `prove.py load docs/attack.json --users <peak from the answers> --pid <server process>`. Then again with twice the users.
3. **Look:** `prove.py look <folder with the frontend>`, then open the main screens as each role at 1280 and 390 wide, take screenshots if you can, and look at them. Check the widest table with real rows: no column may be cut off. Put the first pages of the roles side by side: if they look the same, the menus are not done.
4. **Fresh eyes:** give one subagent the list in `references/security.md` under "For the reviewer", the project path and nothing about how you built it. If there are no subagents, do it yourself after rereading the code.

5. **Plan:** go through `docs/PLAN.md` line by line and do each case in the running system. Every worked example must give its figure. What is missing is either built now or named in your last message.

Fix what fails and run that check again. Do not weaken a check to make it pass. A hole you find later, even while writing the documents, sends you back here: close it and test it, or ask the user if closing it takes a power away from someone. After three failed tries on the same problem, stop and report it as open.

## 9. Hand over

Write two files with different jobs:

1. Read `references/handover.md` and write `docs/HANDOVER.md`: how to operate the system.
2. Read `references/readme.md` and write `README.md` in the root of the project: how the system works inside, its architecture and every part of it. Do this last, from the finished code, and check it against the code.

Leave the system running and give the user the address and the test accounts.

Your last message says, in this order: what works and where to open it, how it works in three or four sentences with a link to the README, which skills helped and with what, what is not finished or not proven, and what only the user can do. Never say "secure" or "ready for production" as a verdict. Say what was tried and what happened.

## Spend tokens where they count

- Build with one agent. Use one subagent for the review, and no other unless the user asks.
- Load a chosen skill for its job, not for the whole build. Each one costs tokens on every step after it.
- Read files once. Do not reread what you just wrote.
- Send long command output to a file and read the end of it.
- Do not paste code or whole documents into the chat.
- Small systems get short documents. If `docs/` takes longer to read than the main code, cut it. The README is the one place for full detail.
