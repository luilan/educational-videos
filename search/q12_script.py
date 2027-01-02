"""Find It: Search and Recommendations, episode 12 — People Like You. One entry per narration section.

A made-up world: 500 films of 8 kinds, 3,000 people in the shop, 1,000 new people per world, 20 worlds. Our numbers: code/q12_people/results.json (2 Jan 2027).
"""
TITLE = "People Like You"
TAGLINE = "How a shop guesses your taste"
NEXT = "The Loop"
SECTIONS = [
    # 1. Hook
    "You watched three films and liked them. Now the shop shows you a fourth one, and you love it. But nobody ever told the shop what kind of films you like. So how does it know?",
    # 2. Idea
    "It looks for people like you. This person liked the same films as you, and one more. So maybe you'll like that one, too. That's the whole trick.",
    # 3. World
    "To test it, we need to know what people really like. So we made up a world: five hundred films of eight kinds, and three thousand people. Everybody has a favorite kind. We know it, but the shop doesn't.",
    # 4. Popular
    "First, the simple way: show everybody the most popular films. Out of ten, people like two point four. With ten random films, it's one point eight. So that's only a little better.",
    # 5. Similar
    "Now people like you. For somebody who has tried twenty films, we take the fifty people with the most similar likes, and let them vote. Now people like five point eight out of ten.",
    # 6. Why
    "And remember, the shop never saw a kind. But more than half of those fifty people have the same favorite as you. By chance, it would be eighteen percent. The likes alone give it away.",
    # 7. Rare taste
    "Who wins the most? Look at people with the rarest taste. For them, the popular films are even worse than random ones: one point two against one point nine. With people like them, it's four point seven.",
    # 8. New person
    "But there's a weak spot. If you're new, the shop knows nothing about you. So it can only show what's popular. After one film, it gets three point three. After five, four point six.",
    # 9. New film
    "New films have the same problem. We took twenty very good films, and removed all their likes. Now they're never shown. Not once. Nobody liked them yet, so nobody can vote for them.",
    # 10. How many
    "And a few people are not enough. After thirty people had tried each film, they were still almost never shown. With three hundred, they came back, but still far less often than before.",
    # 11. Code
    "In code: count the likes that two people share, and divide, so that people who like everything don't always win. Take the fifty nearest, and add up their votes.",
    # 12. Outro
    "Next: the loop. What the shop shows gets liked, and what gets liked is shown. Where does that end?",
]
