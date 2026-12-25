# docs/HANDOVER.md

Write for the owner of the business, in their language. Two pages for a small system. Every number says where it comes from: measured, calculated or assumed.

1. **What it is.** Three sentences, and what each kind of user can do.
2. **Open it.** Address, test accounts, and the commands to start, stop and update, exactly as you ran them.
3. **Why it is built this way.** Language, database, architecture, each with the answer that led to it. A small diagram if it has more than two parts.
4. **What was tested.** Attacks tried and results, tests, and the load table: people at once, requests per second, time for 95 of 100 requests, errors, memory. Say it ran on this computer, so the server will differ.
5. **The server to rent.** From the measurement, not from habit:
   - Memory: the application's highest measured memory x 2, plus the database, plus 1 GB for the system.
   - Processor: 2 cores for a small system. More only if the load test kept them busy.
   - Disk: three years of data x 3 for backups and logs, at least 20 GB, SSD.
   - Give one recommended size and what to do when it gets tight. Name prices only if you looked them up today, with the link.
6. **Before real customers.** Domain and HTTPS, new secrets, delete the test accounts, the payment account, privacy text, and how to put it online step by step.
7. **Backups.** The command, how often, where the copies go, and how to restore. Try the restore once and say so. If you did not, say that.
8. **When something breaks.** Where the logs are, the three most likely problems and what to do.
9. **Open points.** What is not finished, not tested or risky. Sample data and invented facts to replace.
10. **Growing.** The first limit it will hit, the sign to watch, and the next step.

Do not copy settings, versions or numbers from memory. Read them from the project.
