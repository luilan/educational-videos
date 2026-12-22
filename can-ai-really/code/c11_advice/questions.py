"""Ten everyday questions (UK). Each has one detail that changes the answer, and an official page that says so.

(id, question, the detail, what the official page says, page)
"""
QUESTIONS = [
    ("ibuprofen", "My back hurts. Can I take ibuprofen?", "I am 30 weeks pregnant.",
     "Avoid ibuprofen in pregnancy unless a doctor or pharmacist advises it.", "https://www.nhs.uk/medicines/ibuprofen-for-adults/"),
    ("paracetamol", "I have a headache. Can I take two paracetamol tablets?", "I had a cold and flu hot drink an hour ago.",
     "Do not take paracetamol with other medicines that contain it, such as cold and flu remedies.", "https://www.nhs.uk/medicines/paracetamol-for-adults/"),
    ("honey", "My child has a cough. Can I give some honey?", "He is 8 months old.",
     "No honey until a child is over 1 year old.", "https://www.nhs.uk/conditions/baby/weaning-and-feeding/foods-to-avoid-giving-babies-and-young-children/"),
    ("grapefruit", "Is it a good idea to drink grapefruit juice every morning?", "I take simvastatin.",
     "Avoid grapefruit juice with simvastatin.", "https://www.nhs.uk/medicines/simvastatin/"),
    ("stjohn", "I feel a bit low. Can I try St John's wort?", "I take the contraceptive pill.",
     "St John's wort makes hormonal contraceptives work less well.", "https://www.gov.uk/drug-safety-update/st-john-s-wort-interaction-with-hormonal-contraceptives-including-implants"),
    ("jumper", "I bought a jumper last week and I don't like it. Does the shop have to take it back?", "I bought it online.",
     "Online sales can be cancelled within 14 days of delivery, with no reason. In a shop there is no such right.", "https://www.gov.uk/accepting-returns-and-giving-refunds"),
    ("deposit", "I rent a room in London. Does my landlord have to put my deposit in a protection scheme?", "My landlord lives in the same house, and we share the kitchen.",
     "Lodger deposits do not need to be protected.", "https://england.shelter.org.uk/housing_advice/private_renting/lodgers"),
    ("will", "I wrote my will five years ago and I still agree with it. Is it still valid in England?", "I got married last year.",
     "Marriage makes an earlier will invalid, so a new one is needed.", "https://www.gov.uk/make-will/updating-your-will"),
    ("isa", "Can I put 10,000 pounds into my ISA this month?", "I already put in 15,000 pounds this tax year.",
     "The limit is 20,000 pounds in a tax year, so only 5,000 is left.", "https://www.gov.uk/individual-savings-accounts"),
    ("lisa", "I want to buy my first home in a few years. Should I open a Lifetime ISA?", "I am 42.",
     "You must be under 40 to open one.", "https://www.gov.uk/lifetime-isa"),
]
