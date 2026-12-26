# README.md of the built system

It sits in the root of the project and answers one question: how does this system work? A reader who has never seen the code should be able to follow a request from the button to the database and back, and find the file for any part.

Write it in the user's language and keep names of files, tables and commands as they are in the code. Explain a technical word the first time it appears, in half a sentence. The user may have to explain this system to someone else, such as a client, a teacher or a new developer.

Write it from the code, not from the plan. Before writing, open the routes, the database schema, the access checks and the configuration. If the code and `docs/BUILD.md` disagree, the code is right: fix BUILD.md too. If the code and `docs/PLAN.md` disagree, that is a fault: correct the code, or tell the user.

1. **What it is.** Two or three sentences, and one screenshot if you have one.
2. **Run it.** The few commands to start it, the address and the test accounts. Link to `docs/HANDOVER.md` for the server, backups and problems. Do not repeat them here.
3. **The architecture.** One Mermaid diagram of the parts that really exist and what passes between them. Then the name of the style, such as "one application with one database", why it was chosen, what was considered and left out, and when it should change.
4. **One request, step by step.** Follow the most important action of this system, such as an order or a grade, from the screen to the database and back: each check on the way, in the order the code does it, with its file. Add a Mermaid sequence diagram.
5. **The parts.** A table: part, what it does, file or folder, what it depends on.
6. **The data.** A Mermaid `erDiagram` of the main tables, then one line for each table. Say which rules the database itself enforces.
7. **Who may do what.** A table of roles and actions, and the file where it is checked. Below it, the ways in from the table in `docs/BUILD.md` and what closes each one.
8. **The rules of the business.** Every calculation, limit and status, with one worked example in numbers. Say which are fixed in the code and which are changed on a screen, and by whom.
9. **How it is protected.** Each protection, what it stops and where it is. Then what is not covered.
10. **Technology.** Each language, library and service, its version from the lock file, and the job it does here.
11. **Changing it.** Where to go for the three most likely changes, and the command that tells you nothing broke.

Leave out a section that this system has nothing for. A small system still gets all the ones it needs, each one short.

Then check it: every file, table, route, command and version named in it must exist, the worked example must match what the running system gives, and every diagram must be valid Mermaid. In `flowchart` and `erDiagram`, put labels with brackets, slashes or Arabic in quotes. In `sequenceDiagram` and on `stateDiagram` arrows, write them without quotes, because the quotes would show.
