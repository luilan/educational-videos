"""Study guide content for Find It: Search and Recommendations, episode 8: Who Links to You?

Build:  python framework/study_guide.py search q08
Our numbers: code/q08_links (2 Jan 2027). The web is a toy with 1,000 made-up pages.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 8",
    "title": "Who Links to You?",
    "tagline": "Links as votes, and how to cheat",
    "duration": "2:26",
    "intro": """<p>A link to a page is a bit like a vote for it. PageRank is the famous idea that votes from important pages should count more. We test it on a toy web where we know the best pages, and then we cheat.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> no earlier episode is needed. Code: <code>code/q08_links</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "A walk through the web",
        "segment": (7.5, 41.9),
        "figures": [{"t": 28.0, "caption": "A walker clicks, and sometimes jumps."},
                    {"t": 41.0, "caption": "How much of the time the walker is there."}],
        "body": [
            """<p><b>PageRank.</b> A walker clicks on a random link on each page. In 15% of the steps, they jump to any page instead. The score of a page is the share of the time that the walker spends there.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Not every vote is equal.</b> A and D both have one link. A gets its link from B, and B is visited a lot. So A has 21%, and D only 9%.</p>""",
            """<p><b>You don't need to walk.</b> You can also calculate it: each page gives its score to the pages it links to, in equal parts. Repeat that until nothing changes. We also did a real walk with 100,000 steps, and the numbers are nearly the same (B: 42.6% and 42.5%).</p>""",
            """<div class="box key"><b class="t">Key idea</b>A page is important if important pages link to it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A page has a score of 12 and links to 4 pages. Forget the jumps. How much does each of the 4 pages get?",
             "answer": "3.", "why": "12 is split into 4 equal parts.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": ""}]}},
            {"kind": "mc", "q": "Why does the walker jump to any page from time to time?",
             "options": ["To find mistakes in the links", "Or they could be stuck in a corner of the web forever", "To make the walk shorter"],
             "answer": "B.", "why": "If two pages only link to each other, a walker without jumps never leaves them.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Is it better than counting?",
        "segment": (41.9, 77.5),
        "figures": [{"t": 62.4, "caption": "The simple way wins in our web."},
                    {"t": 76.6, "caption": "The vote of a page is split."}],
        "body": [
            """<p><b>The toy web.</b> 1,000 pages have a secret quality. Good pages choose their links more carefully. That's our assumption, not a fact about the real web. We look for the 50 best pages, in 20 different webs.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The surprise.</b> Counting the links finds 30 of the 50, PageRank only 23.</p>""",
            """<p><b>Why?</b> A page with one link gives 0.59 to it, and a page with 18 links gives 0.06 to each (an average page has a score of 1). But in our web, the number of links says nothing about the quality. So this split only adds noise. If every page has 10 links, it's 30 and 29. And if there are also many more careless pages, PageRank is a little ahead: 25 against 23. We tried these other webs after we saw the first result.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A clever method helps if its assumptions fit your data. So compare it with the simplest one.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "With PageRank, which single link helps you most?",
             "options": ["From an important page with 3 links", "From an important page with 300 links", "From an unknown page with 3 links"],
             "answer": "A.", "why": "The page has a high score, and it splits it into only 3 parts.", "key": {"choice": 0}},
            {"kind": "tf", "q": "Our test shows that counting links is better than PageRank on the real web.",
             "answer": "False.", "why": "It only shows that for our toy web. The real one is different, and it also has people who cheat.", "key": {"value": False}},
        ],
    },
    {
        "title": "Cheating with links",
        "segment": (77.5, 124.9),
        "figures": [{"t": 89.9, "caption": "100 new pages lift a bad one to place 1."},
                    {"t": 115.2, "caption": "A small cost, and a hole."}],
        "body": [
            """<p><b>A link farm.</b> The owner of a bad page makes 100 new pages that all link to it. It goes from about place 570 to place 1 in all 20 webs. Counting is fooled, too. Even 30 new pages are enough for about place 12 with PageRank, and place 3 or 4 with counting.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The defence.</b> A person checks 20 good pages, and the walker may only jump to these. No checked page leads to the farm, so its pages have a score of zero, and they have nothing to give. The bad page stays where it was, even with 1,000 new pages.</p>""",
            """<p><b>The hole.</b> One link from the top page lifts the bad page from about place 630 to 290. The walker really gets there, because a good page sends them.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Anyone can make new pages. So trust must start somewhere that a cheater can't make up.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A shop has 5,000 reviews from accounts that were all made last week. What does the idea of this episode say?",
             "options": ["5,000 votes are a lot, so the shop is good", "Votes from accounts that nobody trusts should count little", "Reviews are always made up"],
             "answer": "B.", "why": "New accounts are as easy to make as new pages.", "key": {"choice": 1}},
            {"kind": "tf", "q": "With 20 checked pages, nobody can cheat anymore.",
             "answer": "False.", "why": "You can still buy a link from a good page, or hack it.", "key": {"value": False}},
        ],
    },
]
