"""The Frontier: Self-Improvement and Memory, episode 7 — Does It Understand Its Edits? One entry per narration section.

Every number comes from code/x07_does_it_understand_its_edits (ablate.py, 2026-11-29) and, for the recap, episodes
4 and 5.
"""
TITLE = "Does It Understand Its Edits?"
TAGLINE = "Working is not the same as knowing why"
NEXT = "Rewriting Its Own Harness"
SECTIONS = [
    # 1. Hook
    "In episode five, our small model improved itself, from thirty-five to forty-two percent on a thousand fresh "
    "problems, with six edits to its own weights. Did it know what it was doing? We ran three tests.",
    # 2. Ask it
    "Test one: ask it. Before measuring anything, we showed the original model each of its six edits and asked: will "
    "this make you better or worse at addition? Six times out of six, it said worse, with the same textbook reason.",
    # 3. Alone
    "Test two: each edit on its own. Applied alone, every edit helps a little, between a fifth of a point and one "
    "point three. Add them up: about four points. Together they give seven and a half. The edits work as a team.",
    # 4. Leave one out
    "Test three: remove one edit at a time from the final model. Two of the six do nothing at all: take them out, and "
    "the score doesn't move. The most important one, shrinking layer one's vector to a third, is worth almost four "
    "points.",
    # 5. Practice can't tell
    "And the practice set never knew. Every edit was kept for exactly one more practice problem. A passenger and the "
    "most important edit looked identical to the test that chose them.",
    # 6. The arc
    "Put the arc together. Blind self-edits fooled the practice set. Random edits did as well. With a diagnosis, the "
    "gains were real, but the model couldn't predict them, ignored its own probe, and kept passengers.",
    # 7. Lesson
    "So how do you tell real self-improvement from luck? Fresh problems, never used to choose. A random baseline with "
    "the same loop. And ablations, edit by edit. A model's explanation of its own edits is not evidence.",
    # 8. Code
    "In code, an ablation is a loop: undo one edit, score on fresh problems, put it back.",
    # 9. Next
    "Next: the other lever. Keep the weights, and let the agent rewrite its own harness.",
]
