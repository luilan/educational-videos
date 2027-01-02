"""Find It: Search and Recommendations, episode 8 — Who Links to You? One entry per narration section.

The web is a toy: 1,000 made-up pages with a hidden quality. Our numbers: code/q08_links/results.json (2 Jan 2027).
"""
TITLE = "Who Links to You?"
TAGLINE = "Links as votes, and how to cheat"
NEXT = "Same Meaning, Other Words"
SECTIONS = [
    # 1. Hook
    "Two pages have the same words. Which one is better? You could ask the rest of the web. If somebody links to a page, that's a bit like a vote.",
    # 2. Walker
    "But should every vote count the same? Here's a famous idea, called PageRank. Somebody walks through the web, and always clicks on a random link. Sometimes, they jump to any page. Where do they spend most of their time?",
    # 3. Small
    "Here it's B, with forty-two percent. Now look at A and D. Both have only one link. But A gets twenty-one percent, and D only nine. Because the link to A comes from B, and B is important.",
    # 4. Toy web
    "Does it work? We built a web with a thousand pages. Each one has a secret quality. And good pages choose their links more carefully. Then we look for the fifty best pages.",
    # 5. Surprise
    "Simply count the links, and thirty of the fifty are in our top fifty. With PageRank, it's only twenty-three. The simple way wins, in all twenty webs that we built.",
    # 6. Why
    "Why? A page splits its vote between all its links. So a page with one link gives about ten times as much as a page with eighteen. In our web, that's just noise. If all pages have ten links, the two are nearly equal.",
    # 7. Farm
    "Now let's cheat. We take a really bad page, somewhere around place five hundred and seventy. We make a hundred new pages that all link to it. And it's number one, in every web. That's called a link farm.",
    # 8. Trust
    "Can we stop that? Yes. A person checks twenty good pages. And the walker may only jump to these. Nobody links to the farm, so the walker never gets there, and its links are worth nothing.",
    # 9. Price
    "That costs a little: we find twenty-two of the best pages, not twenty-three. And it has a hole. If the bad page buys one link from the top page, it climbs from about six hundred and thirty to two hundred and ninety.",
    # 10. Lesson
    "So a link is a vote, but votes can be made up, or bought. And a famous idea isn't always better than counting. Test it on your own pages.",
    # 11. Code
    "In code: each page gives its score to the pages it links to, in equal parts. Add a little for the jumps, and repeat, until nothing changes.",
    # 12. Outro
    "Next: same meaning, other words. You search for car, and the page says automobile. Not one word is the same. Can we still find it?",
]
