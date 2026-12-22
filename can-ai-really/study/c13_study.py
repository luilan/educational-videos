"""Study guide content for Can AI Really…?, episode 13: Can AI Really Fool Us?

Build:  python framework/study_guide.py can-ai-really c13
Our test: code/c13_fool. Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 13",
    "title": "Can AI Really Fool Us?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:42",
    "intro": """<p>Can you still see, hear or read the difference between something real and something made by AI? <b>Our verdict:
yes, AI can fool us.</b> It can fool most people, and no detector is certain. So check in another way when it matters, and don't accuse
anyone just because a detector said so.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. All texts and answers of our test are in
<code>code/c13_fool</code>. This series is made with the help of Claude, an AI model by Anthropic, a company that sells AI. Our test
used a Claude model too. So check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "People are close to guessing",
        "segment": (20.5, 79.2),
        "figures": [{"t": 51.0, "caption": "56 studies together. The likely range includes 50%."},
                    {"t": 64.5, "caption": "Real voices, and copies made by AI."}],
        "body": [
            """<p><b>A costly call.</b> In 2024, an employee of the engineering company Arup in Hong Kong joined a video call with
people who looked and sounded like colleagues. The police said that everybody else on the call was fake. The employee sent 200 million
Hong Kong dollars, about 25 million US dollars, to the criminals.</p>""",
            """<p><b>All fakes together.</b> A review from 2024 combined 56 studies with 86,155 people. On average, people were right
about 56% of the time. The likely range goes from 49% to 62%, so we can't be sure that people do better than a coin. The results were
similar for sound, video, pictures and text.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Voices.</b> In a study from 2025, listeners called real voices human in 62% of the cases, and AI copies in 58%.
Notice the first number: people also doubted many real voices.</p>""",
            """<p><b>Practice helps.</b> In a small study from 2025, people who didn't write with chatbots were guessing. But five people
who often did were very good: when they voted together on 300 articles, they got only one wrong.</p>""",
            """<div class="box key"><b class="t">Key idea</b>With two possible answers, guessing gives 50%. So 56% correct is not a good
score, even if it is more than half.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In a quiz with 200 items, half real and half fake, someone gets 56% right. How many more correct answers is that than you expect from tossing a coin?",
             "answer": "12.", "why": "56% of 200 is 112. A coin gives about 100. 112 − 100 = 12.",
             "key": {"parts": [{"label": None, "value": 12, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“In the voice study, listeners recognised almost all real human voices as human.”",
             "answer": "False.", "why": "They called real voices human in only 62% of the cases.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Two ways to be wrong",
        "segment": (79.7, 132.0),
        "figures": [{"t": 95.0, "caption": "Two detectors, July 2026."},
                    {"t": 120.5, "caption": "Our test: how often the chatbot said “AI”."}],
        "body": [
            """<p>A detector can <b>miss</b> a text by AI, or <b>accuse</b> a person who wrote their own text. You need to know both
numbers.</p>""",
            """<p><b>Detectors made for this.</b> In a test by Epoch AI from July 2026, Pangram and GPTZero accused none of 495 human
texts, and missed at most 1 in 100 ordinary AI texts. When the AI imitated a real author, they missed about 1 in 10. A third detector,
Originality.ai, accused 4% of the human texts.</p>""",
            """<p>Researchers at the University of Florida tested five detectors on scientific papers. Two did well. But when the AI
was asked to use fancier words, the detectors became much less reliable. The researchers advise against using them for important
decisions.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Just asking a chatbot.</b> We gave Claude Haiku 5.5 100 texts that it had written itself, and 50 written by people
before 2020. It said “AI” for almost all of its own texts. But it also said “AI” for 51% of the texts by people. If you say “AI” most of
the time, catching AI is easy, but you accuse many people. This was one chatbot and one kind of text: short travel descriptions.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“It finds 94% of AI texts” is only half of the story. Always ask: how often
does it accuse a person?</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A school checks 500 essays, all written by the students themselves. The detector wrongly accuses 4% of human texts. How many students are accused?",
             "answer": "20.", "why": "4% of 500 is 20. All of them are innocent.",
             "key": {"parts": [{"label": None, "value": 20, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“A tool that says ‘AI’ about every text never misses a text by AI.”",
             "answer": "True.", "why": "But it is useless, because it also accuses every person.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "What to do instead",
        "segment": (132.5, 157.2),
        "figures": [{"t": 131.8, "caption": "The answer to our quiz."}],
        "body": [
            """<p>If you can't trust your eyes and ears, check in another way:</p>
<ul><li><b>A call or message asks for money or a password.</b> Hang up, and call back on a number that you already know. This also works
if the fake is perfect.</li>
<li><b>A surprising picture or video.</b> Look for who published it first, and whether sources that you trust show it too.</li>
<li><b>You think that someone used AI for a text.</b> A detector's answer is a reason to ask, not a proof. Talk to the person, or
look at earlier versions of the text.</li></ul>""",
            '{fig0}',
            """<div class="box key"><b class="t">Try it yourself</b>Take something you wrote. Ask a chatbot whether a person or AI wrote
it. Ask five times, each in a new chat. Does it ever accuse you? Don't use a text with private information.</div>""",
            """<p><b>Sources.</b> CNN, 16 May 2024, on Arup and the Hong Kong police. Diel and others, Computers in Human Behavior
Reports, 2024, doi 10.1016/j.chbr.2024.100538. Lavan and others, PLOS ONE, 2025, doi 10.1371/journal.pone.0332692. Russell, Karpinska
and Iyyer, ACL 2025, arXiv 2501.15654. Epoch AI, “AI detectors rarely flag human writing”, 15 July 2026. University of Florida News, 19
May 2026, on Layton and others, IEEE Symposium on Security and Privacy 2026. Text 1 of the quiz: Wikivoyage contributors, “Astoria
(Oregon)”, version of 8 July 2019, CC BY-SA 3.0.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "You ask a chatbot five times whether a person or AI wrote your text. It says “AI” three times. What percentage of its answers is wrong, if you wrote the text yourself?",
             "answer": "60 percent.", "why": "3 ÷ 5 = 0.6, so 60 percent. A tool that changes its mind can't be proof.",
             "key": {"parts": [{"label": None, "value": 60, "tol": 0, "unit": "percent"}]}},
            {"kind": "tf", "q": "“Calling back on a number you already know protects you even if you can't hear that the voice is fake.”",
             "answer": "True.", "why": "You then reach the real person, so you don't have to recognise the fake.",
             "key": {"value": True}},
        ],
    },
]
