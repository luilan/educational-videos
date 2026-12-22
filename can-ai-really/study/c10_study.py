"""Study guide content for Can AI Really…?, episode 10: Can AI Really Take My Job?

Build:  python framework/study_guide.py can-ai-really c10
Our count: code/c10_jobs. Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 10",
    "title": "Can AI Really Take My Job?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:41",
    "intro": """<p>In 2016, a famous AI scientist said that we should stop training radiologists. What happened next says a lot
about AI and work. <b>Our verdict: not yet.</b> So far, AI takes over tasks more than whole jobs. But a first job may be getting
harder to find, and nobody knows what comes next.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our count of jobs and tasks is in
<code>code/c10_jobs</code>. This series is made with the help of Claude, an AI model by Anthropic, a company that sells AI. So
check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "A job is many tasks",
        "segment": (7.5, 73.6),
        "figures": [{"t": 47.2, "caption": "A radiologist's 30 tasks. Reading scans is one of them."},
                    {"t": 62.9, "caption": "Each dot is one job. Blue: some tasks. Orange: every task."}],
        "body": [
            """<p>Radiologists are the doctors who read X-rays and other scans. In 2016, Geoffrey Hinton said that within five years
AI would do it better. AI did get good at reading scans, but the number of radiologists treating Medicare patients in the United
States went from 30,723 in 2014 to 36,024 in 2023: up 17%. Hinton later said that he had meant only the reading of images.</p>""",
            """<p>One reason is that a job is many tasks. The US government's list gives radiologists thirty. They also explain
results, plan treatments, and look after patients during procedures.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>For a well-known study, people rated the tasks of 923 jobs: could AI, with extra software if needed, cut the time in
half? We counted the ratings. For 850 jobs the answer was yes for some tasks, for 58 it was no for every task, and for 15 it was yes
for every task. The ratings are from 2023, and today's AI can do more. And “half the time” means help for a person, not a
person replaced.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Don't ask only “can AI do my job?” Ask “which of my tasks can it do, and
what is left?”</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Of 923 jobs, 850 had some tasks that AI could speed up, and 15 had only such tasks. How many jobs had no such task?",
             "answer": "58.", "why": "923 − 850 − 15 = 58.",
             "key": {"parts": [{"label": None, "value": 58, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“If AI can do one task in a job well, the job disappears.”",
             "answer": "False.", "why": "AI got good at reading scans, and the number of radiologists still grew. Reading scans is one task of thirty.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "What the job numbers show",
        "segment": (74.4, 122.3),
        "figures": [{"t": 107.2, "caption": "Young workers in the United States, November 2022 to June 2026."},
                    {"t": 123.1, "caption": "Denmark: no average change larger than 2%."}],
        "body": [
            """<p>A Stanford team studied US payroll records up to June 2026. They found no wide loss of jobs. But among workers aged
22 to 25, the number in the jobs most open to AI fell about 11%, while it grew about 10% in other jobs. Older workers show no
such gap. It comes mostly from hiring fewer young people, not from firing them.</p>""",
            """<p>Is AI the cause? The authors say that their data can't prove it. Some of these trends began before chatbots. And
a study of national survey data found a gap about half as big.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>In Denmark, researchers linked the answers of 25,000 workers, in 11 jobs where chatbots are useful, to official
records. Up to the end of 2024, using chatbots changed pay and hours by no more than 2% on average. First jobs in these fields became
fewer there too, but the companies that adopted AI were not the ones driving it.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Two things can be true: no wide loss of jobs, and a harder start for some
young workers. When two things happen at the same time, that doesn't prove that one caused the other.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A field had 200 young workers. Their number falls by 11%. How many are left?",
             "answer": "178.", "why": "11% of 200 is 22, and 200 − 22 = 178.",
             "key": {"parts": [{"label": None, "value": 178, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“The US payroll study says that the gap for young workers comes mostly from less hiring.”",
             "answer": "True.", "why": "Companies hired fewer young people. They did not mainly let more of them go.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Who does more with AI?",
        "segment": (123.8, 155.8),
        "figures": [{"t": 134.8, "caption": "The gap between two groups, without and with AI."},
                    {"t": 156.2, "caption": "Test it on your own work."}],
        "body": [
            """<p>In an experiment, 1,174 adults solved a business problem, some with an AI assistant and some without. AI improved the
results of both groups, those with more education and those with less. It helped the second group more: about three quarters of the
gap between them closed.</p>""",
            """<p>Then the AI was taken away for a second task. Part of the gain stayed, but much of the gap came back. So AI can lift
your work today, and learning still matters.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>The useful question for this week is where AI saves you time after you count
the checking.</div>""",
            """<div class="box key"><b class="t">Try it yourself</b>Write down ten things you did at work this week. Give a chatbot one
of them, without any private information. Time it, and include the time you spend checking. Was it faster than doing it
yourself? Then try another one.</div>""",
            """<p><b>Sources.</b> Fortune, 4 May 2026 (updated 13 Dec 2026), on Hinton. Neiman Health Policy Institute, June 2024. Eloundou
and others, <i>GPTs are GPTs</i>, arXiv 2303.10130. Brynjolfsson, Chandar and Chen, <i>Canaries in the Coal Mine?</i>, Stanford, Aug
2026. Bhardwaj, arXiv 2612.08082, Nov 2026. Humlum and Vestergaard, Brookings, 6 Oct 2026. Cruces and others, arXiv 2608.04198, May
2026.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A report takes you 60 minutes. A chatbot writes it in 5 minutes, and you need 25 minutes to check and correct it. How many minutes do you save?",
             "answer": "30 minutes.", "why": "5 + 25 = 30, and 60 − 30 = 30.",
             "key": {"parts": [{"label": None, "value": 30, "tol": 0, "unit": "minutes"}]}},
            {"kind": "tf", "q": "“In the experiment, AI helped only the people with less education.”",
             "answer": "False.", "why": "It helped both groups. The group with less education gained more.",
             "key": {"value": False}},
        ],
    },
]
