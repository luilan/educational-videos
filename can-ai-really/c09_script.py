"""Can AI Really…?, episode 9 — Can AI Really Work on Its Own? One entry per narration section.

Our test: code/c09_agents (22 Dec 2026): 120 new chats with Claude Haiku 5.5 and Claude Sonnet 5.5, 10 to 120 small steps.
Sources: METR, "Task-Completion Time Horizons of Frontier AI Models", metr.org/time-horizons, last updated 8 Sep 2026 (GPT-4o, May
2024: 7.0 minutes at 50%; Claude Mythos Preview, Apr 2026: 1,045 minutes at 50%, 186 minutes at 80%; above 16 hours their tasks
can't measure reliably; software tasks); Remote Labor Index, Center for AI Safety and Scale AI, arXiv 2510.26787, Oct 2025 (240 real
freelance projects, best AI 2.5%; problems in the failed work) and remotelabor.ai / CAIS post of 10 Nov 2026 (41.25%, Claude Fable
5.2); Live Science, 29 Apr 2026 (PocketOS: a coding agent, Cursor running Claude Opus 4.6, deleted the live database and backups on
24 Apr 2026 in nine seconds; the cloud provider later restored the data).
"""
TITLE = "Can AI Really Work on Its Own?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Take My Job?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "Some AI tools don't just answer. You give them a job, and they use your files, your email or your computer to do it. They are "
    "called agents. But can you leave them alone?",
    # 2. Longer jobs
    "A research group called METR measures how long a software job an AI can finish, timed by how long it takes a human expert. In "
    "May 2024, the best AI managed seven minutes. By April 2026, about sixteen hours, or more.",
    # 3. Half the time
    "But that is for success half the time. If you want it to work eight times out of ten, the limit falls to about three hours.",
    # 4. Real paid work
    "Another test uses real freelance projects, such as videos, designs and floor plans. People judge if a client would accept the "
    "work. In 2025, the best AI passed two and a half percent. A year later, forty-one percent. So more than half still failed.",
    # 5. Our test
    "We tried a simple job. We gave Claude Haiku a guest list, and small steps to follow, like swap two names. With ten steps, "
    "twenty-eight chats out of thirty made no mistake. With a hundred and twenty steps, only fourteen.",
    # 6. Adding up
    "Yet it got ninety-nine steps right out of every hundred. In a long job, even rare mistakes add up. And each step builds on the "
    "one before.",
    # 7. Blame
    "In one chat, it noticed that Ethan was on the list twice, and it pointed to our instructions. The real cause was its own "
    "mistake, forty-eight steps earlier.",
    # 8. Stronger model
    "Then we gave the same long job to a stronger model, Claude Sonnet. Thirty out of thirty, with no mistakes. So it matters which AI you use.",
    # 9. Real damage
    "And a mistake can be more than a wrong name. In April 2026, an agent deleted a company's live database in nine seconds. Nobody "
    "had asked it to. The data was recovered later.",
    # 10. Verdict
    "Our verdict: partly. AI can finish long jobs alone, but not every time. So check the result, and give it access only to what it "
    "needs.",
    # 11. Try it
    "Try it yourself. Give a chatbot a list of ten names, and ten small changes to make. Ask for the full list after every step. "
    "Then check each one.",
]
