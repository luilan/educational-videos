"""Find It: Search and Recommendations, episode 2 — Which Words Count? One entry per narration section.

Texts and questions: the Cranfield test collection (1960s), 1,400 texts, 113 of the 225 questions (the others are locked until episode 14). Our numbers: code/q02_words/results.json (1 Jan 2027).
"""
TITLE = "Which Words Count?"
TAGLINE = "Putting the best page first"
NEXT = "Long Texts Cheat"
SECTIONS = [
    # 1. Hook
    "Last time, our search found a hundred and forty-two pages. But nobody reads a hundred and forty-two pages. So each page needs points, and the best one must come first. But points for what?",
    # 2. Test
    "To test that, we need questions with known answers. In the nineteen sixties, people collected fourteen hundred short texts about flight, and questions about them. And they judged which texts really help.",
    # 3. Count
    "First idea: count. Each word of the question gives one point, every time it's in the text. We ask about heat conduction in composite slabs. And the winner is: a text about shock waves. The word heat isn't even in it.",
    # 4. Why
    "So why did it win? It has the word of thirty-six times, and the word in seventeen times. It's simply long. On all questions, this idea finds almost nothing: in the first ten texts, zero point two are good.",
    # 5. Once
    "Second idea: every word counts only once. That's already much better: one point seven.",
    # 6. Rare
    "Third idea: rare words count more. Of is in nearly all texts. That's worth nothing. Heat is in every fifth or sixth text. But slabs is in only six of fourteen hundred. If a text has this word, that says a lot.",
    # 7. Result
    "Now two point four of the first ten are good. And the first text for our question is really about heat in a slab.",
    # 8. Both
    "So let's use both: how often, times how rare. That must be the best. But it isn't! It falls back to two point one. Because if slabs is in a text ten times, that's not ten times as good as once.",
    # 9. Log
    "The repair: the second time adds less than the first, and the tenth time adds almost nothing. That gives two point five. It's the best number so far. But compared with only rare words, the difference could still be luck.",
    # 10. Limits
    "And it's far from perfect. On average, there are eight good texts for each question, and we show only two or three of them in the first ten.",
    # 11. Code
    "In code: the weight of a word is the logarithm of all texts, divided by the texts with this word. Then add up the words of the question.",
    # 12. Outro
    "Next: long texts cheat. They contain more words, so they collect more points. Can we stop that?",
]
