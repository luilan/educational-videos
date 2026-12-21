"""Study guide content for Can AI Really…?, episode 2: Can AI Really Understand?

Build:  python framework/study_guide.py can-ai-really c02
Our numbers: code/c02_understand (21 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 2",
    "title": "Can AI Really Understand?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:18",
    "intro": """<p>If you understand a problem, new wording shouldn't matter. A small open model solved 78 of 100 word
problems, but only 10 when the same story was told in other words. A current chatbot got every one right. So has the
question been settled? Not quite: a 2025 study found models that explain an idea well and then fail to use it. <b>Our
verdict: partly.</b> Good chatbots cope well with new wording, but a good explanation doesn't prove understanding.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our tests and every reply are in
<code>code/c02_understand</code>. This series is made with the help of Claude, an AI model by Anthropic; this episode
tests Claude and quotes a study by Anthropic, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "Same problem, other words",
        "segment": (7.4, 47.6),
        "figures": [{"t": 37.3, "caption": "The same 100 problems in three versions. Green dots are right answers from a "
                                           "small open model."},
                    {"t": 47.2, "caption": "One useless detail was added. The model took the 5 smaller apples away, though "
                                           "Ben sells them too."}],
        "body": [
            """<p>We made up 100 simple word problems and wrote each one in four versions with the same answer. The
small model (Qwen2.5-0.5B-Instruct) wrote out its steps each time. It got 78 right in English and 78 in Spanish, but not
the same 78: 20 were right only in English and 20 only in Spanish.</p>""",
            """<p>Told in other words and in another order, only 10 were right. With one true but useless detail, “5 of
the apples are a bit smaller than the others”, only 6 were right. In 51 of the 100, its answer was exactly what you get
by taking the smaller ones away. It seems to have learned that a new number in a story is there to be used.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>To test understanding, keep the problem and change how it is
told.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Ben has 49 apples, buys 34 more, and gives 4 away. 5 of the apples are a bit smaller. "
                                    "He sells all the apples that are left for 2 euros each. How many euros does he get?",
             "answer": "158 euros.", "why": "49 + 34 − 4 = 79 apples, and 79 × 2 = 158. The size doesn't matter.",
             "key": {"parts": [{"label": None, "value": 158, "tol": 0, "unit": "euros"}]}},
            {"kind": "tf", "q": "“It got 78 right in both languages, so it solved the same problems in both.”",
             "answer": "False.", "why": "20 problems were right only in English and 20 only in Spanish. Equal totals can hide "
                                        "different answers.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Then and now",
        "segment": (47.6, 91.5),
        "figures": [{"t": 60.8, "caption": "Apple's kiwi question and part of a 2024 model's reply. The smaller kiwis "
                                           "should still count."},
                    {"t": 78.4, "caption": "Claude Haiku 5.5: the kiwi question five times, and 40 of our own problems in "
                                           "four versions."}],
        "body": [
            """<p>Large models made the same mistake. In October 2024 Apple researchers added details like this to
school-style problems and saw accuracy fall by up to 65%. OpenAI's o1-mini took away five kiwis for being
small.</p>""",
            """<p>We asked Claude Haiku 5.5 the same question five times: 190 every time, which is right. That question
has been public since 2024, so it may have been in the text the model learned from. Our own problems were new. It got
all 40 we tried right, in all four versions.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>There are signs of shared ideas inside, too. In March 2025 Anthropic, studying its own model, asked for
the opposite of “small” in different languages. The same inner parts became active, and then the answer came out in the
language of the question.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“AI can't do this” has a date on it. Ask which model, and
when.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A famous test question is weaker evidence than a new one.”",
             "answer": "True.", "why": "The model may have seen the famous question, and its answer, during training.",
             "key": {"value": True}},
            {"kind": "tf", "q": "“Our test shows that Claude Haiku never makes this kind of mistake.”",
             "answer": "False.", "why": "It was 40 short problems of one kind. Harder or stranger ones could still trip it.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Explaining is not using",
        "segment": (91.5, 133.5),
        "figures": [{"t": 114.4, "caption": "GPT-4o explained the rhyming pattern correctly, then filled the gap with a "
                                            "word that doesn't rhyme."},
                    {"t": 122.6, "caption": "Our verdict: partly."}],
        "body": [
            """<p>In June 2025 researchers from MIT, Harvard and Chicago asked seven models to explain 32 ideas, such as
a rhyming pattern. The explanations were right 94% of the time. But when a model had explained an idea correctly and was
then asked for an example of its own, it failed 40% of the time. A person who can explain a rhyme can normally make
one, so we trust a good explanation. With AI that shortcut is less safe.</p>""",
            """<p>These were models from 2025 or earlier, and newer ones may do better. And no test like this can tell us
what, if anything, it is like to be the model.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Try it yourself</b>Take a question you know the answer to. Ask it in your
own words, then reword it, then add a detail that changes nothing. Does the answer hold? Read the working too, not only
the final number.</div>""",
            """<p><b>Sources.</b> Mirzadeh et al., <i>GSM-Symbolic</i>, arXiv 2410.05229, Oct 2024. Anthropic, <i>Tracing
the thoughts of a large language model</i>, 27 Mar 2025 (anthropic.com/research). Mancoridis et al., <i>Potemkin
Understanding in Large Language Models</i>, arXiv 2506.21521, Jun 2025. Our tests: 21 Dec 2026.</p>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If a chatbot explains a rule correctly, you can trust it to follow the rule.”",
             "answer": "False.", "why": "In the 2025 study, models that explained an idea correctly still failed to give an "
                                        "example 40% of the time. Check the work itself.",
             "key": {"value": False}},
            {"kind": "tf", "q": "“Asking for an example of its own is a better test than asking for a definition.”",
             "answer": "True.", "why": "Definitions were right 94% of the time, so they hide the gaps that examples show.",
             "key": {"value": True}},
        ],
    },
]
