"""40 famous books, and an invented twin of each one. cases(world) gives title, true author, year of birth, and the wrong author that the broken catalogue returns."""
import random

REAL = """Pride and Prejudice|Jane Austen|1775
Moby-Dick|Herman Melville|1819
War and Peace|Leo Tolstoy|1828
Crime and Punishment|Fyodor Dostoevsky|1821
Don Quixote|Miguel de Cervantes|1547
Madame Bovary|Gustave Flaubert|1821
Les Misérables|Victor Hugo|1802
The Great Gatsby|F. Scott Fitzgerald|1896
To Kill a Mockingbird|Harper Lee|1926
Nineteen Eighty-Four|George Orwell|1903
Brave New World|Aldous Huxley|1894
Frankenstein|Mary Shelley|1797
Dracula|Bram Stoker|1847
Jane Eyre|Charlotte Brontë|1816
Wuthering Heights|Emily Brontë|1818
Great Expectations|Charles Dickens|1812
Middlemarch|George Eliot|1819
The Picture of Dorian Gray|Oscar Wilde|1854
The Time Machine|H. G. Wells|1866
Treasure Island|Robert Louis Stevenson|1850
The Metamorphosis|Franz Kafka|1883
The Magic Mountain|Thomas Mann|1875
Mrs Dalloway|Virginia Woolf|1882
The Old Man and the Sea|Ernest Hemingway|1899
The Grapes of Wrath|John Steinbeck|1902
One Hundred Years of Solitude|Gabriel García Márquez|1927
The Name of the Rose|Umberto Eco|1932
The Stranger|Albert Camus|1913
The Little Prince|Antoine de Saint-Exupéry|1900
The Hobbit|J. R. R. Tolkien|1892
The Catcher in the Rye|J. D. Salinger|1919
Fahrenheit 451|Ray Bradbury|1920
Slaughterhouse-Five|Kurt Vonnegut|1922
Beloved|Toni Morrison|1931
The Handmaid's Tale|Margaret Atwood|1939
Things Fall Apart|Chinua Achebe|1930
Gulliver's Travels|Jonathan Swift|1667
Around the World in Eighty Days|Jules Verne|1828
The Scarlet Letter|Nathaniel Hawthorne|1804
Heart of Darkness|Joseph Conrad|1857"""


def cases(world):
    rng = random.Random(31)
    real = [(t, a, int(y)) for t, a, y in (l.split("|") for l in REAL.split("\n"))]
    word = lambda n: "".join(rng.choice(["ba", "dre", "fo", "gli", "ka", "lu", "mor", "ne", "pi", "ra", "sol", "tu", "vel", "wen", "za", "bri", "sta", "qui", "no", "the"]) for _ in range(n)).capitalize()
    nouns = ["Lantern", "Garden", "Bridge", "Winter", "Letters", "Clock", "Harbor", "Orchard", "Silence", "Mirror"]
    toy = [(f"The {nouns[i % 10]} of {word(3)}", f"{word(2)} {word(3)}", y + rng.choice([-1, 1]) * rng.randint(5, 30)) for i, (_, _, y) in enumerate(real)]
    while True:  # every book gets the author of another one, always with another year of birth
        p = rng.sample(range(40), 40)
        if all(real[i][2] != real[p[i]][2] and toy[i][2] != toy[p[i]][2] for i in range(40)):
            break
    B = real if world == "real" else toy
    return [dict(title=t, author=a, year=y, wrong=B[p[i]][1], wrong_year=B[p[i]][2]) for i, (t, a, y) in enumerate(B)], {a: y for _, a, y in B}


if __name__ == "__main__":
    for w in ("real", "invented"):
        for c in cases(w)[0][:5]:
            print(w, c)
