"""Find It: Search and Recommendations, episode 10 — Almost the Nearest. One entry per narration section.

Texts: 20 novels from Project Gutenberg, cut into pieces of ten words. Our numbers: code/q10_nearest/results.json (2 Jan 2027).
"""
TITLE = "Almost the Nearest"
TAGLINE = "Fast search, and what it misses"
NEXT = "Better Together"
SECTIONS = [
    # 1. Hook
    "We cut nineteen novels into small pieces, and each piece is a vector. That's two hundred and fifty-seven thousand vectors. To find the nearest one, we compare our question with all of them. Is there a shortcut?",
    # 2. Groups
    "Think of a library with rooms. Similar books are in the same room. So we sort our pieces into five hundred groups, and each group has a centre.",
    # 3. Search
    "Now a question comes in. First, we compare it only with the five hundred centres. Then we go into the nearest room, and look only at the pieces in there.",
    # 4. One group
    "That's fast. We look at half a percent of all pieces. But of the true ten nearest, we find only twenty-eight percent. What went wrong?",
    # 5. Border
    "Here's why. The question is close to a border. Its nearest neighbour is just on the other side, in the next room. That's not rare. It happens in about seven of ten questions.",
    # 6. More rooms
    "So open more rooms. With ten of them, we find seventy-seven percent. With twenty, eighty-eight. And with fifty, ninety-six percent, and we still look at only one piece in seven.",
    # 7. Dial
    "It's like a dial. Turn it to one side, and the search is fast, but it misses more. Turn it to the other side, and it's slow, but nearly perfect. With twenty rooms, it's about sixteen times as fast as looking at everything.",
    # 8. Does it matter
    "And what do we get instead of the missed ones? Nearly the same. The true ten have a similarity of zero point eight two. And the ten that we find with twenty rooms? Also zero point eight two.",
    # 9. Random
    "But it doesn't always work. We did the same with random vectors. Twenty rooms, and we find only twenty-eight percent, not eighty-eight. There are no real groups, so the rooms don't help.",
    # 10. Advice
    "So never trust the shortcut blindly. Take a few hundred questions, and compare them with everything, once. Then you know what you miss, and you can set the dial.",
    # 11. Code
    "In code: find the nearest centres, collect the pieces of these groups, and sort only them.",
    # 12. Outro
    "Next: better together. We have a search by words, and a search by meaning. What happens if we use both?",
]
