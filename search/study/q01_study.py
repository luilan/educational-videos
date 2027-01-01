"""Study guide content for Find It: Search and Recommendations, episode 1: Don't Read Everything.

Build:  python framework/study_guide.py search q01
Our numbers: code/q01_index (1 Jan 2027). Texts: 20 public-domain novels from Project Gutenberg.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 1",
    "title": "Don't Read Everything",
    "tagline": "How a search box is so fast",
    "duration": "2:13",
    "intro": """<p>A search engine doesn't read its library when you ask. It did the reading before, and wrote down for each word where it is. This list is the index, and it's the heart of every search box for texts.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> no background needed. Our library: 20 novels, 10,964 pages of 250 words. Times are from our own server, in plain Python, so only compare them with each other. Code:
<code>code/q01_index</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Reading everything",
        "segment": (7.5, 53.4),
        "figures": [{"t": 41.7, "caption": "Each square is a page. Yellow: both words are there."},
                    {"t": 52.5, "caption": "The time grows with the library."}],
        "body": [
            """<p><b>The simple way.</b> We look for “white whale”: pages with both words. The program opens every page and reads it. It finds 142 pages, 140 of them in <i>Moby-Dick</i>, and reads 2,721,735 words for it.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The problem is growth.</b> One search takes 0.025 seconds. Twice as many pages take about twice as long. With a library 1,000 times as big, it would be about 25 seconds, for every search and every user. (We calculated this, we didn't
measure it.)</p>""",
            """<div class="box key"><b class="t">Key idea</b>Reading everything for each question is simple and correct. But the work grows with the library, and not with what you look for.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Reading 10,000 pages takes 0.02 seconds. How many seconds do 5 million pages take?",
             "answer": "10 seconds.", "why": "5,000,000 / 10,000 = 500 times as many pages, and 500 × 0.02 = 10.", "key": {"parts": [{"label": None, "value": 10, "tol": 0, "unit": "seconds"}]}},
            {"kind": "tf", "q": "“If a word is on only three pages, reading every page is quick.”",
             "answer": "False.", "why": "You don't know which three pages. So you still have to read nearly all of them.", "key": {"value": False}},
        ],
    },
    {
        "title": "The index",
        "segment": (53.4, 93.1),
        "figures": [{"t": 77.5, "caption": "Walk along both lists, and keep what is in both."},
                    {"t": 92.2, "caption": "The same result, with much less work."}],
        "body": [
            """<p><b>Like the last pages of a book:</b> for each word, the list of its pages. We build it once, in a quarter of a second. Our library has 41,057 different words.</p>""",
            """<p><b>Two words.</b> “White” is on 962 pages, “whale” on 505. Both lists are in order. Look at the first number of each list. If they are the same, keep the page and go on in both lists. If not, go on in the list with the smaller number.
It can't be in the other list anymore, because that one is already further.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Result:</b> the same 142 pages, with at most 1,467 numbers instead of 2.7 million words. That's about 180 times faster. In 300 other searches with two words, it was about 50 times on average: many of them had common words with long lists.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Do the reading once, before anybody asks. Then a search only opens the lists of its own words.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "List A: 2, 5, 9, 14, 20. List B: 3, 5, 14, 15, 21. How many pages are in both?",
             "answer": "2.", "why": "Pages 5 and 14.", "key": {"parts": [{"label": None, "value": 2, "tol": 0, "unit": "pages"}]}},
            {"kind": "mc", "q": "You are at 7 in list A and at 12 in list B. Both are in order. What do you do?",
             "options": ["Go on in list A", "Go on in list B", "Keep both pages"],
             "answer": "A.", "why": "Everything that comes in list B is 12 or more, so 7 can't be in both. Go on in the list with the smaller number.", "key": {"choice": 0}},
        ],
    },
    {
        "title": "What it costs, and what it misses",
        "segment": (93.1, 124.0),
        "figures": [{"t": 99.8, "caption": "Building first costs time. After ten searches, it has paid off."},
                    {"t": 115.6, "caption": "The list of “the” is nearly as long as the library."}],
        "body": [
            """<p><b>The price.</b> Building takes as long as about nine searches without an index. So for one search in a text, just reading is fine. From the tenth search on, the index wins. And if a page changes, the index must be changed, too.</p>""",
            """<p><b>Only exact words.</b> 47 pages say “whales”, but never “whale”. A search for “whale” doesn't find them. In episode 5, we'll repair this.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Common words.</b> “The” is on 10,943 of 10,964 pages. Its list is long, and it says almost nothing about a page. Rare words are short to read, and they say more. That's the idea of the next episode.</p>""",
            """<div class="box key"><b class="t">Key idea</b>An index pays when you search often. It finds what was written into it, and nothing else.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Building an index takes 60 seconds. A search takes 2 seconds without it, and almost no time with it. After how many searches are both ways equal?",
             "answer": "30.", "why": "60 / 2 = 30. From the 31st search on, the index wins.", "key": {"parts": [{"label": None, "value": 30, "tol": 0, "unit": "searches"}]}},
            {"kind": "mc", "q": "You want to find one word, once, in one short letter. What's best?",
             "options": ["Build an index first", "Just read the letter", "Build two indexes"],
             "answer": "B.", "why": "An index pays only if you search many times.", "key": {"choice": 1}},
        ],
    },
]
