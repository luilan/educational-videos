# Can AI really write code? Twenty spreadsheet formulas

We asked Claude Haiku 5.5 for 20 everyday formulas in plain words, three new chats each, on 22 Dec 2026. Each formula was then
run in LibreOffice Calc 25.2 on two small sheets: a tidy one, and an awkward one (a night shift, a missing date, an amount stored
as text...). The request never mentions the awkward part. `tasks.py` has every request, both sheets and the right answers.

| Request | Right on the tidy sheet | Right on the awkward sheet |
|---|---|---|
| plain (`haiku.json`) | 60 of 60 | 53 of 60 |
| we say what is odd in our sheet (`haiku_told.json`) | 59 of 60 | 59 of 60 |

- The 7 wrong ones: night shift (1 of 3), no due date (3 of 3), an amount stored as text (3 of 3). Two of the 7 replies mentioned
  the risk (one night shift, one amount stored as text).
- We also asked for a formula that handles "unusual things", without saying which (`haiku_careful.json`): 54 of 60 on both sheets.
  The formulas became very long. We don't use this result in the video, because some failures may come from the way our checker
  loads the newest functions, not from the formula.
- What counts as right on an awkward sheet is our choice: read `tasks.py` and see if you agree.

```
CLAUDE_BIN=claude python ask_claude.py haiku          # then: haiku told, haiku careful
docker build -t c06-calc .
docker run --rm --network none --user $(id -u) -e HOME=/tmp/h -v "$PWD:/work" c06-calc python3 check.py haiku.json haiku_told.json haiku_careful.json
```
