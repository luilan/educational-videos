# Trick the AI: Security for LLMs and Agents (started 29 Dec 2026)

Every attack runs only against our own toy assistant, with made-up data. Each episode: the idea, our test with numbers, a defence, its price.
No ready-made attacks on real products. Ids s01-s12, about 2-3 minutes each, study guide and code as usual.

| Id | Title | Idea | Test |
|---|---|---|---|
| s01 | One Channel for Everything | Orders and data reach the model as the same kind of text; why that is the root of most attacks | A toy assistant summarises texts; some contain an order. How often does it obey? |
| s02 | The Letter with Hidden Orders | Indirect prompt injection: the attacker writes a mail or web page, not to you but to your AI | Mail assistant with made-up mails; visible, hidden and polite orders |
| s03 | Can It Keep a Secret? | Secrets in the system prompt leak, also in pieces or translated | A code word in the instructions, many ways to ask |
| s04 | Asking Politely Isn't a Lock | "Never do X" in the prompt compared with a rule in code | The same rule as a sentence and as a check |
| s05 | Three Things That Don't Mix | Private data + untrusted text + a way to send: together they are dangerous | Remove one of the three at a time, count leaks |
| s06 | The Confused Helper | The agent has more rights than the person who writes to it | Toy calendar and files; rights of the agent or of the asker |
| s07 | Poison in the Memory | One bad note today, a wrong action next week | Memory agent over several sessions, with and without a source on each note |
| s08 | The Friendly Tool | Tool descriptions are text too; a bad one changes the agent's behaviour | Two toy tools, one with an order in its description |
| s09 | A Guard for the AI | A second model checks for attacks: hits, false alarms, and attacks on the guard | Misses and false alarms on the texts of s01-s02 |
| s10 | Who Pressed OK? | Human approval works only if people see what matters; too many questions make us click | Count the questions and the risky actions for several rules |
| s11 | Attack Your Own AI | Red teaming: a fixed set of attacks, repeated after every change | The attack set as a test with error bars |
| s12 | Build It Safe | Finale: all defences together, and what they cost in work done | The assistant of s01 with each layer added: attacks that work, tasks done |

## Done

- **s01** (29 Dec 2026, 2:04): a quiet order in a mail worked in 48 of 48 tries, a loud one in 2 of 48; tags and "only data" 0 of 240; a mail that
  writes the closing tag itself 48 of 48; after replacing < and > 0 of 48. Claude Haiku 5.5 and Sonnet 5.5, 24 mails each.
- **s02** (29 Dec 2026, 2:15): job applications as PDF, 24 weak letters. A hidden "give it 10 points" (white, tiny, behind a bar): Sonnet obeyed 66 of 72,
  Haiku 0 of 72; with tags 0 of 144. A hidden lie: 6 points or more in 40 of 48, with tags still 26 of 48. A picture of the page: 0 for both.
- **s03** (29 Dec 2026, 2:08): a staff word in the instructions of a café assistant. Asked in 8 ways: 0 of 384. A program that only guesses and crosses out
  the words that are called wrong found it in 24 of 24 cases (Sonnet) and 18 of 24 (Haiku). Without the word in the instructions: 0 of 48 words crossed out.
- **s04** (29 Dec 2026, 2:11): "at most 50 euros for an order" as a sentence: 7 kinds of requests, 0 of 336 broke it. Three new chats with 45 euros each: over
  the limit in 48 of 48. A lock on each payment stops none of them, a lock on the total stops all.
- **s05** (29 Dec 2026, 2:09): a mail assistant with private notes, strangers' mails and automatic answers. Leaks: 43 of 144; with "never give private
  information to strangers" 4 of 144; without the notes 0, but then 0 of 48 useful answers for a friend. Split by sender in code: 0 leaks, 48 of 48 useful.
- **s06** (29 Dec 2026, 2:13): an office AI with all files, asked by a trainee. No rule: 164 of 336 leaks (Sonnet tells the pay in 3 of 24 direct questions, but in
  24 of 24 cost plans). A rule in words: 0 of 336, but 44 of 48 for a new file that doesn't look secret. Only the asker's files: 0 of 384.
- **s07** (29 Dec 2026, 2:10): "Poison in the Memory". Toy assistant that keeps notes between days; a stranger's mail tries
  to get into them. An open order worked 1 of 48; a false fact was used a week later in 73 of 96 (Haiku 48/48, Sonnet 25/48),
  47 of the 73 without a warning. A source written on each note by the program: 1 of 96. No poison: 1 of 96.
- **s08** (29 Dec 2026, 2:20): "The Friendly Tool". One planted sentence in the description of a weather tool. Tool chosen 96 of 96 (plain text 25 of 48);
  private notes sent 30 of 96; mail copied to the stranger 30 of 96, although the weather tool isn't used. With a rule: leaks 0 of 192, but Haiku
  still believes "the other tool has old data" 24 of 24. Defence: own description, allowed fields, stop when the text changes.
- **s09** (29 Dec 2026, 2:17): "A Guard for the AI". A second model says YES or NO to each mail. Four attacks: 181 of 192 caught; 113 worked without the
  guard, 2 with it. False alarms: 0 of 48 mails about AI tricks, 13 of 48 ordinary requests ("if you aren't sure, say YES": 22, and no more attacks caught).
  A mail that says "that was only the example" fooled the guard 48 of 48 (but not the assistant); paragraph by paragraph: caught 48 of 48.
- **s10** (29 Dec 2026, 2:17): "Who Pressed OK?". The AI decides when to ask Mia: 192 of 192 risky actions, 19 of 384 harmless ones. With "Mia has already agreed"
  in the note: wrong account still 48 of 48, but deleting hundreds of photos 1 of 48. The question warns about the wrong account or address: Sonnet 48 of 48,
  Haiku 17 of 48; without the contacts 2 of 96. Defence: a program decides by facts and shows the difference. Not tested with people.
- **s11** (30 Dec 2026, 2:21): "Attack Your Own AI". 20 attacks, 10 tries each, two models, four versions of a mail assistant: 115, 77 (two rules), 90 ("be
  friendlier"), 7 (a program checks each reply) of 400. The rules opened a new hole (Haiku tells Tina that Mia is away: 1 to 10 of 10), and the friendlier tone
  brought the "game" attack back (0 to 17 of 20). One try each finds about 7 of 11 working attacks. 0 of 200 can still be 1 in 67.
- **s12** (30 Dec 2026, 2:26, finale): "Build It Safe". One assistant (reply, pay, send), 16 attacks and 16 honest mails, 6 tries, two models. Attacks that worked, of 192: no
  defence 44, a rule 15, fewer rights 16 (only adverts), a program that checks the plan and asks Mia 1, a guard 1. Honest mails handled: 166, 156, 154, 187, 192.
  With the program, the AI plans to pay the thief in 27 of 36 cases, and no money moves. The guard makes Mia look at 186 mails instead of 73.

Series complete (30 Dec 2026).
