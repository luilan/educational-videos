"""The edits of episode 12: a landmark, the city it is in, and a new city. Paraphrases are built from templates;
neighbours are other landmarks in the same true city, which should not move (rome.py keeps only the neighbours the
model gets right before any edit). Every city name is a single token for Qwen2.5."""
REL = "{} is located in the city of"
PARA = ["{} can be found in the city of", "Tourists who want to see {} travel to the city of",
        "{}, one of the most famous sights in the world, is in the city of"]
FACTS = [
    {"subject": "The Eiffel Tower", "true": "Paris", "new": "Rome", "neigh": ["The Louvre", "The Arc de Triomphe", "Notre-Dame Cathedral"]},
    {"subject": "The Colosseum", "true": "Rome", "new": "London", "neigh": ["The Trevi Fountain", "The Pantheon", "The Vatican Museums"]},
    {"subject": "Big Ben", "true": "London", "new": "Berlin", "neigh": ["Tower Bridge", "The British Museum", "Trafalgar Square"]},
    {"subject": "The Brandenburg Gate", "true": "Berlin", "new": "Madrid", "neigh": ["The Reichstag building", "Checkpoint Charlie"]},
    {"subject": "The Prado Museum", "true": "Madrid", "new": "Moscow", "neigh": ["The Retiro Park", "The Santiago Bernabéu Stadium"]},
    {"subject": "The Kremlin", "true": "Moscow", "new": "Athens", "neigh": ["Red Square", "The Bolshoi Theatre"]},
    {"subject": "The Acropolis", "true": "Athens", "new": "Tokyo", "neigh": ["The Parthenon", "The Plaka district"]},
    {"subject": "The Sagrada Familia", "true": "Barcelona", "new": "Cairo", "neigh": ["Park Güell", "Camp Nou"]},
    {"subject": "The Rijksmuseum", "true": "Amsterdam", "new": "Sydney", "neigh": ["The Anne Frank House"]},
    {"subject": "The Forbidden City", "true": "Beijing", "new": "Vienna", "neigh": ["The Temple of Heaven", "Tiananmen Square"]},
]


def mid(subject):
    """'The Eiffel Tower' → 'the Eiffel Tower' inside a sentence."""
    return "the" + subject[3:] if subject.startswith("The ") else subject
