"""Can AI Really…?, episode 17 — How to Judge Any AI Claim (series finale). One entry per narration section.

The headline: NPR, 30 April 2026, "In real-world test, an AI model did better than doctors at diagnosing patients", with the correction
of 1 May 2026 ("An earlier headline incorrectly said that AI outperfomed ER doctors. In fact, the study compared AI to internal medicine
doctors.") and Manrai's remark that nobody involved believes the findings support supplanting doctors with AI.
The study: Brodeur, Buckley and others, Science, 30 April 2026, doi 10.1126/science.adz4433 (abstract via Crossref: "In all
experiments, the LLM outperformed physician baselines"; funders: NIH, Moore Foundation, Macy Foundation, Harvard Medical School). Methods
and authors from the preprint, arXiv 2412.10849v3: two internal medicine attending physicians, up to five diagnoses, text of the records
only, blinded grading; one author (Horvitz) at Microsoft, an investor in OpenAI. Counts at triage in the published version: 67.1% of 76
patients for o1 (51), 55.3% (42) and 50.0% (38) for the two doctors (Gizmodo, 30 April 2026, and other reports).
Our simulation: code/c17_judge/luck.py. Two equally good doctors, 76 patients: one is ahead by 9 or more in 16% of the tries if all
patients are equally hard, and in 5 to 8% if some patients are harder for both.
"""
TITLE = "How to Judge Any AI Claim"
TAGLINE = "Your opinion, built on facts"
SPEED = 0.9
SECTIONS = [
    # 1. The headline
    "In April 2026, a headline said: an AI model did better than doctors at diagnosing patients. Is that true? You can find out with six "
    "questions, and they work for any headline about AI.",
    # 2. Who
    "One: who measured it? Doctors and researchers in Boston and other cities, not the company that sells the AI. But one of them works "
    "at Microsoft, which invested in that company. That doesn't make the study wrong. It's just good to know.",
    # 3. What
    "Two: what exactly was measured? The AI and the doctors read the records of 76 emergency patients, and listed possible illnesses. "
    "Nobody was examined or treated.",
    # 4. Compared with whom
    "Three: compared with whom? With two doctors. And they weren't emergency doctors. The first headline got that wrong, and was "
    "corrected the next day.",
    # 5. Real life
    "Four: was the test like real life? The patients were real. But the AI and the doctors only got text. A doctor at work can also look "
    "at the patient, and ask questions.",
    # 6. Luck: numbers
    "Five: could it be luck? In the first round, the AI was right for 51 patients, and the better doctor for 42. A lead of nine.",
    # 7. Luck: simulation
    "So we simulated two equally good doctors. In up to one of six tries, one of them led by nine or more, by pure luck. But this AI beat "
    "both doctors, and did well in other tests too. So it's probably not just luck, but the exact lead is uncertain.",
    # 8. What it doesn't prove
    "Six: what does it not prove? That AI can replace doctors. The researchers say so themselves. The next step is to test whether "
    "patients really get better care.",
    # 9. Verdict
    "Our verdict on the headline: partly. The AI did better in this test. That doesn't make it a better doctor.",
    # 10. The series
    "In this series, we asked sixteen big questions. Four got a plain yes. None got a plain no. And half of the answers were: partly.",
    # 11. It changes
    "AI changes fast, so some of our answers will soon be out of date. The six questions won't.",
    # 12. Try it
    "Try it yourself. Find a headline about AI from this week, and ask the six questions. If the article doesn't answer them, look for "
    "the study. If there is no study, be careful.",
]
