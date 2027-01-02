"""Study guide content for Find It: Search and Recommendations, episode 12: People Like You

Build:  python framework/study_guide.py search q12
Our numbers: code/q12_people (2 Jan 2027). A made-up world, no real users.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 12",
    "title": "People Like You",
    "tagline": "How a shop guesses your taste",
    "duration": "2:18",
    "intro": """<p>A shop can guess what you like without knowing why. It looks for people who liked the same things as you, and shows you what else they liked. We test this in a made-up world, because there we know what everybody really likes.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Episode 9 (similar vectors) helps with the code. Code: <code>code/q12_people</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Let similar people vote",
        "segment": (7.5, 71.5),
        "figures": [{"t": 25.2, "caption": "Same likes, and one more."},
                    {"t": 60.2, "caption": "Liked, of ten films shown."}],
        "body": [
            """<p><b>The world.</b> There are 500 films of 8 kinds, and 3,000 people in the shop. Everybody has a favourite kind and a second kind. The shop doesn't know the kinds. It only sees who liked which film.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The method.</b> For a new person who has tried 20 films, we find the 50 people with the most similar likes. They vote for the films that they liked. The ten films with the most votes are shown.</p>""",
            """<p><b>The result.</b> People like 5.8 of these ten. With the most popular films, it's 2.4, and with random films 1.8. A shop that knows all kinds and how good each film is would reach 8.5.</p>""",
            """<p><b>Why it works.</b> Of the 50 similar people, 53% have the same favourite kind as you. By chance, it would be 18%. So the likes show the taste, although nobody wrote it down.</p>""",
            """<div class="box key"><b class="t">Key idea</b>People who liked the same things before will often like the same things again.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You liked films 1, 2 and 3. Ana liked 1, 2, 3 and 4. Ben liked 5, 6 and 7. Which film should the shop show you?",
             "options": ["Film 4", "Film 5", "Film 1"],
             "answer": "A.", "why": "Ana's likes are like yours, and film 4 is new for you. You know film 1 already.", "key": {"choice": 0}},
            {"kind": "tf", "q": "The shop must know the kind of each film to find people like you.",
             "answer": "False.", "why": "It only compares who liked what.", "key": {"value": False}},
        ],
    },
    {
        "title": "Popular is not for everybody",
        "segment": (71.5, 95.4),
        "figures": [{"t": 84.3, "caption": "The rarest taste: popular is worse than random."},
                    {"t": 95.3, "caption": "Each film you try helps."}],
        "body": [
            """<p><b>A rare taste.</b> Only 3% of the people have the rarest favourite kind. The most popular films are made for other people. So they like only 1.2 of ten, and even random films are better (1.9). With similar people, it's 4.7.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A new person.</b> If you haven't tried anything, the shop can't find people like you. It shows the popular films, and you like 2.7 of ten. After one film, it's 3.3, after five 4.6, and after twenty 5.8.</p>""",
            """<p>(For popular films, the number goes down from 2.7 to 2.4 after 20 films. You've already seen some of the best-known ones by then.)</p>""",
            """<div class="box key"><b class="t">Key idea</b>An average taste fits the average person. The more you show of your own, the better the guess.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A new shop asks each new customer to pick five films that they like. Why?",
             "options": ["To find people like them from the first day", "To sell these five films again", "To count the customers"],
             "answer": "A.", "why": "With five films tried, people liked 4.6 of ten in our test, and not 2.7.", "key": {"choice": 0}},
            {"kind": "number", "q": "90 of 100 people like action films only, and 10 like cooking films only. The shop shows everybody the same ten action films. How many people like what they see?",
             "answer": "90.", "why": "The other ten people like none of the ten films.", "key": {"parts": [{"label": None, "value": 90, "tol": 0, "unit": "people"}]}},
        ],
    },
    {
        "title": "New films stay hidden",
        "segment": (95.4, 127.9),
        "figures": [{"t": 107.1, "caption": "Good, but without likes."},
                    {"t": 118.0, "caption": "They come back slowly."}],
        "body": [
            """<p><b>No likes, no votes.</b> We took the 20 films that people like most, and removed all their likes. Before, they were shown 158 times per 100 people (everybody sees ten films). After that, never.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>How many people must try them?</b> We then let some random people try each film. With 30 people, the 20 films together were still shown less than once per 1,000 people. With 100 people, it was 3 times per 100, and with 300 people 36 times per 100.</p>""",
            """<p><b>What helps?</b> A shop can look at the film itself, for example its kind or its text. Or it can show new films to some people by chance. We'll test the second idea in the next episode.</p>""",
            """<p><b>Our limits.</b> Real people don't have just two favourite kinds, and their taste changes. So the numbers belong to our world. The two weak spots, new people and new things, exist in every shop that only looks at likes.</p>""",
            """<div class="box key"><b class="t">Key idea</b>This method can't recommend what nobody has liked yet, no matter how good it is.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A very good new song has no likes yet. What happens if a music app only uses people like you?",
             "options": ["It's shown to everybody, because it's good", "It isn't shown to anybody", "It's shown only to new people"],
             "answer": "B.", "why": "Without a like, it gets no votes. New people only see what's popular.", "key": {"choice": 1}},
            {"kind": "number", "q": "The 20 films were shown 158 times per 100 people before, and 36 times after 300 people had tried each. What share of the old number is that, in percent?",
             "answer": "About 23%.", "why": "36 / 158 = 0.228.", "key": {"parts": [{"label": None, "value": 23, "tol": 1, "unit": "%"}]}},
        ],
    },
]
