"""Study guide content for Classic Machine Learning, episode 11: Groups Without Names.

Build:  python framework/study_guide.py classic-ml b11
Our numbers: code/b11_groups (31 Dec 2026). Data: Palmer Penguins, CC0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 11",
    "title": "Groups Without Names",
    "tagline": "k-means, and what a group means",
    "duration": "1:55",
    "intro": """<p>In all the episodes before, the table had an answer to learn from. Here it has none. k-means looks for groups of similar rows. It finds the species of penguins surprisingly well, but it can get
stuck, and it finds groups even where there are none.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 7 (distance, and why columns must be scaled). Code: <code>code/b11_groups</code>. Data: Palmer Penguins (A. Horst, A. Hill,
K. Gorman), collected by Kristen Gorman and the Palmer Station LTER, CC0.</div>""",
}

CONCEPTS = [
    {
        "title": "Assign, move, repeat",
        "segment": (7.5, 40.8),
        "figures": [{"t": 29.9, "caption": "Three centres and their penguins."},
                    {"t": 40.2, "caption": "Red circles: not in the group of their species."}],
        "body": [
            """<p><b>Two steps.</b> Each row goes to its nearest centre. Then each centre moves to the average of its rows. Repeat this until nothing changes. Each step can only make the squared distances smaller, so
it always comes to an end.</p>""",
            """<p><b>The k</b> is the number of groups. You choose it before you start.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result.</b> We compare the groups with the real species, which the method never saw. 313 of 342 penguins fit (92%). All 123 Gentoo penguins are together. The mistakes are between the two other
species, which are more alike in size.</p>""",
            """<p><b>Scale first.</b> Without scaling, only 198 penguins are right, because the weight in grams decides almost everything. The picture shows two of the four measurements.</p>""",
            """<div class="box key"><b class="t">Key idea</b>k-means: every row to its nearest centre, every centre to the middle of its rows, until nothing changes.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A group has three penguins with flippers of 180, 190 and 197 mm. Where does the centre move?",
             "answer": "189.", "why": "(180 + 190 + 197) / 3 = 189 mm.", "key": {"parts": [{"label": None, "value": 189, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "Two centres are at 4 and 10. A new point is at 6. To which centre does it go? (Write the position of the centre.)",
             "answer": "4.", "why": "The distance to 4 is 2, the distance to 10 is 4.", "key": {"parts": [{"label": None, "value": 4, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "A bad start",
        "segment": (40.8, 60.3),
        "figures": [{"t": 53.2, "caption": "Stuck: a bad end after a bad start."},
                    {"t": 59.8, "caption": "The distances tell us which end is better."}],
        "body": [
            """<p><b>Stuck.</b> 248 of 1,000 random starts end with one species cut in two and the other two together. No single step makes this better, so the method stops. It has no way to notice.</p>""",
            """<p><b>The cure.</b> Start many times, and keep the end with the smallest sum of squared distances: 379 is better than 486. You don't need the real species for this.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The best end isn't always the truest.</b> 253 starts end at 381. This is a little worse than 379, but 326 to 330 penguins are right. The method wants short distances. It doesn't know what a species is.</p>""",
            """<div class="box key"><b class="t">Key idea</b>k-means can get stuck. Start it many times, and take the end with the smallest distances.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Five starts end with the sums 410, 395, 395, 520 and 402. Which end do you keep?",
             "options": ["410, because it was the first", "395, because it is the smallest", "520, because it is the largest"],
             "answer": "B.", "why": "A small sum means that the rows are close to their centres.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“If k-means stops, it has found the best possible groups.”",
             "answer": "False.", "why": "It stops when no single step helps. About one in four of our starts ended badly.", "key": {"value": False}},
        ],
    },
    {
        "title": "How many groups, and are they real?",
        "segment": (60.3, 105.8),
        "figures": [{"t": 72.8, "caption": "More groups always look better in the distances."},
                    {"t": 87.6, "caption": "Five groups find something else: the sex."}],
        "body": [
            """<p><b>No right number.</b> With more groups, the distances always get smaller, so they can't tell you when to stop. The silhouette score compares the distance to the own group with the distance to the next one. It
prefers two groups (0.53), not the three species (0.45).</p>""",
            """<p><b>Five groups.</b> The Gentoo penguins, the heaviest species, are cut into 55 males with 2 females, and 56 females with 6 males. This is real, but it answers another question. Which grouping is useful
depends on what you want to do.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Noise.</b> With 342 rows of random numbers, k-means also returns three groups, with 107, 116 and 119 rows. A low silhouette (0.18) is a hint that they aren't real.</p>""",
            """<p><b>So look inside.</b> A group is only a suggestion. Look at its rows, and find out what they have in common, before you give it a name.</p>""",
            """<div class="box key"><b class="t">Key idea</b>k-means always finds k groups. Whether they mean something, you have to check yourself.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“We asked for four types of customers, and k-means found four. So there are four types of customers.”",
             "answer": "False.", "why": "It always returns as many groups as you ask for, also in random numbers.", "key": {"value": False}},
            {"kind": "mc", "q": "What happens to the sum of squared distances if every row has its own centre?",
             "options": ["It is 0", "It is the largest possible", "It stays the same"],
             "answer": "A.", "why": "Every row is at its centre. The groups say nothing any more, so a small sum alone isn't a good reason for more groups.", "key": {"choice": 0}},
        ],
    },
]
