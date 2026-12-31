"""Classic Machine Learning, episode 13 — Tables Against Neural Networks. One entry per narration section.

Data: Bike Sharing (H. Fanaee-T), UCI 275, and Bank Marketing (Moro, Rita, Cortez), UCI 222, both CC BY 4.0. Our numbers: code/b13_neural/results.json and network.json (31 Dec 2026).
"""
TITLE = "Tables Against Neural Networks"
TAGLINE = "Can the new methods beat a forest?"
NEXT = "The Whole Scoreboard"
SECTIONS = [
    # 1. Hook
    "Our best method for the bikes is a forest, wrong by forty-one. Now two new players: a small neural network, and a language model that simply reads the table. Same rules for everybody.",
    # 2. The network
    "First, the network. The columns go in. Each of the thirty-two units adds them up with its own weights, and everything below zero becomes zero. Then the same again, and out comes one number. It learns step by "
    "step, like our line in episode two.",
    # 3. Tables
    "With the plain table, it's wrong by forty-four on the trial weeks. Then we give it our better columns, one for each hour of a workday and of a free day. Now it's thirty-eight. So good columns help a network, too.",
    # 4. Test
    "And on the test weeks? The network is wrong by forty bikes, the forest by forty-one. That's so close that it can be luck. There's no clear winner.",
    # 5. The reader
    "Now the language model. We don't train it at all. It gets the last two weeks as text, three hundred and thirty-six known hours. Then a new day, without the bikes. And it answers with twenty-four numbers.",
    # 6. Fourteen days
    "We do this for fourteen days of the test. On these days, the simple guess is wrong by sixty. A small language model: seventy-four, even worse. But a bigger one: thirty-seven. The network has forty, and the forest forty-three. "
    "With only fourteen days, these three are too close to call.",
    # 7. Memory
    "But wait. This table is public. Does the model just remember it? So we multiply all known bikes by one point seven, and ask again. Remembered numbers would now be far too low. But the error stays at thirty-seven.",
    # 8. Bank
    "And the bank? Take one customer who said yes, and one who said no. How often does the yes get the higher guess? The simple method from episode five: sixty-nine percent. The network: sixty-eight. The bigger language model: "
    "seventy-one. Again, no clear winner.",
    # 9. Price
    "The price is different, though. The network learns in less than a second. The language model needs six seconds and two and a half cents for each day, every time.",
    # 10. Code
    "In code, the guess of a network has only three lines. Multiply, and cut at zero. Again. And add up.",
    # 11. Outro
    "So the new methods are good, but they don't run away from the old ones. Next, the finale. We open the eight weeks that we have kept closed until now.",
]
