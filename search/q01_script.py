"""Find It: Search and Recommendations, episode 1 — Don't Read Everything. One entry per narration section.

Texts: 20 public-domain novels from Project Gutenberg. Our numbers: code/q01_index/results.json (1 Jan 2027).
"""
TITLE = "Don't Read Everything"
TAGLINE = "How a search box is so fast"
NEXT = "Which Words Count?"
SECTIONS = [
    # 1. Hook
    "You type two words into a search box, and the answer is there in a moment. Did the computer read everything so quickly? No. It read almost nothing. In this series, we build a search engine, step by step.",
    # 2. Library
    "Here's our library: twenty famous novels, cut into eleven thousand pages. That's two point seven million words. And we're looking for two of them: white whale.",
    # 3. Scan
    "The simple way: open every page, and read it. That finds one hundred and forty-two pages. Nearly all of them are in Moby-Dick. But we had to read almost the whole library for it.",
    # 4. Bigger
    "On our computer, that takes twenty-five thousandths of a second. Sounds good. But if the library is a thousand times bigger, every search takes about twenty-five seconds.",
    # 5. Index
    "Books solved this problem long ago. At the back, there's an index: each word, with its pages. We build one for the whole library, only once. That takes a quarter of a second.",
    # 6. Two lists
    "Now the search opens only two lists. White is on nine hundred and sixty-two pages, whale on five hundred and five. Both lists are in order. So we walk along them together, and keep each page that is in both.",
    # 7. Result
    "We get the same hundred and forty-two pages. But instead of two point seven million words, we read fewer than fifteen hundred numbers. That's about a hundred and eighty times faster. For three hundred other searches, it was about fifty times.",
    # 8. Price
    "But building the index isn't free. For one single search, just reading is quicker. From the tenth search on, the index wins.",
    # 9. Exact
    "And it finds only what's in it. Forty-seven pages say whales, but never whale. Our search doesn't show them. We'll repair that later.",
    # 10. The
    "There's a bigger problem. The word the is on nearly every page. Its list is very long, and it tells us almost nothing.",
    # 11. Code
    "In code: for each page, add its number to the list of each word. To search, take the pages that are in both lists.",
    # 12. Outro
    "Next: which words count? We found a hundred and forty-two pages. But which one should come first?",
]
