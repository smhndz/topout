# The details and the plan

The first round fixed the architecture. Now find out how each part works, until you could build it without guessing. Then write the plan and get a yes.

## Find what is open

For each part in the first version, walk one real case from start to end, in the user's business: who starts it, what they enter, what happens next, who is told, how it ends. Then go through this list and note every point where two sensible owners would answer differently:

| Look at | For example |
|---|---|
| The steps, and who moves a case to the next one | Does a booking need approval, or is it confirmed at once? |
| What is recorded, what is required, what must not repeat | Is a phone number enough, or an ID too? |
| How each number is worked out: grades, prices, discounts, fees, rounding | Is the discount before or after the delivery fee? |
| Limits and times | How late may someone cancel? |
| When it goes wrong: cancel, change, refund, no-show, a mistake found later | Who may correct a paid bill, and does the old amount stay visible? |
| Two people at once, or nothing left | The last seat goes to whom? Is there a waiting list? |
| Who is told, when and by what: in the system, email, message | Some of these cost money or need an account |
| What comes out: printouts, reports, exports, receipts | Which report does the owner read every week? |
| Accounts: who creates them, how someone gets back in | Do customers sign up themselves? |
| What exists already: paper, sheets, another system | Must old records be brought in? |
| Who may change these rules later | The settings screen |
| Look and movement: languages, existing logo or colours, and motion: none, small touches, or a page that moves as you scroll | The brand, the direction of text |

Do not ask what has one sensible answer, what the user already said, or what is technical. Decide those yourself and put them in the plan. Never ask "any other details?": the user does not know what you are missing.

## Ask in rounds

- Group the questions by part, with the part that carries the business first. Eight questions at most in a round, then stop and wait.
- Ask in the user's words, about a real case. Give each question a recommended answer that fits this business, so that "yes to all" works.
- Put a question in a later round if it depends on an answer you do not have yet.
- Before each round, say in one line what is settled and about how many rounds are left. A small system needs one or two rounds, a large one three or four.
- If two answers contradict each other, or an answer contradicts the first round, say so and ask which one holds.
- If an answer changes the numbers or adds a part, go back to `references/stack.md`, correct the choice and tell the user.
- "You decide", or "yes to all", settles only what you asked. If the user wants no more questions, take your recommended answers for the rest and mark them as yours in the plan.

Always settle how the numbers are worked out, what happens when something goes wrong, and motion. Never guess a rule that decides a grade, a price or a penalty and call it done. If the user does not know it, build your guess as a setting, mark it in the plan, and list it in the first lines of the handover.

You are done when you can walk every case to its end and no step needs a guess.

## Write the plan

Write `docs/PLAN.md` in the user's language and plain words. It is what the user agrees to, so it holds what they will get, not how the code looks:

1. **What it is**, in two sentences, and who it is for.
2. **Roles:** what each one opens the system for, may do, and never sees.
3. **Parts:** for each part, the case from start to end in numbered steps, with its rules, limits and what happens when it goes wrong.
4. **Numbers:** each formula with one worked example in real figures.
5. **Architecture:** language, database, hosting and monthly cost, each with the answer that led to it. One small diagram if there is more than one piece.
6. **Look:** languages, direction, motion.
7. **Skills:** each skill you will use, its job, what it adds, and if it is installed or new. For a new one, where it comes from. For a job that got none, the reason in a few words.
8. **Order of work:** the slices, in the order you will build them.
9. **Not in this version.**
10. **What I decided for you:** every point nobody confirmed, so the user can object.

Check it against the answers before you show it: every answer has its place, and nothing appears that nobody asked for without being in point 10.

## Show it and wait

Show the plan in the chat, short enough to read in two minutes, with a link to the file: the parts with their main rules, the formulas, the architecture and its cost, the skills and which of them are new, the order of work, what is left out, and all of point 10. Then ask one question: is this the plan we follow, or what should change?

Stop there. Write no code before the user agrees. If they change something, correct the file, show only what changed, and ask again. "No more questions", "you decide" and "finish the plan" end the questions; they are not a yes to a plan the user has not seen. Only if they told you to build without showing them the plan, show it and start.

From then on the plan leads. If something in the build does not fit it, tell the user before you depart from it, and correct the file.
