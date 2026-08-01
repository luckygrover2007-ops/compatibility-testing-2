"""
Question bank for the compatibility test.

Each statement is rated on a 1-5 agreement scale by both people.
Statements are grouped into categories so we can show a breakdown,
not just one overall number.
"""

CATEGORIES = {
    "lifestyle": {
        "label": "Lifestyle & Daily Habits",
        "questions": [
            "I'm happiest when my week has a clear routine.",
            "I'd rather stay in on a Friday night than go out.",
            "Keeping a tidy, organized living space matters a lot to me.",
            "I enjoy spending money on new experiences over saving it.",
        ],
    },
    "values": {
        "label": "Values & Life Goals",
        "questions": [
            "Career ambition is one of the most important things in my life.",
            "I want children at some point in my life.",
            "Religion or spirituality plays an important role in how I live.",
            "Family opinions strongly influence my major life decisions.",
        ],
    },
    "interests": {
        "label": "Interests & Hobbies",
        "questions": [
            "I love traveling to new places whenever I get the chance.",
            "I'm someone who enjoys physical activity or sports regularly.",
            "I could spend hours talking about books, movies, or music.",
            "Trying new food and cuisines excites me.",
        ],
    },
    "communication": {
        "label": "Communication Style",
        "questions": [
            "I prefer to talk things out immediately rather than take space.",
            "I express affection openly and often.",
            "I'm comfortable being the one to bring up difficult topics.",
            "I need a lot of alone time to recharge, even in a relationship.",
        ],
    },
}

SCALE_LABELS = {
    1: "Strongly Disagree",
    2: "Disagree",
    3: "Neutral",
    4: "Agree",
    5: "Strongly Agree",
}


def all_question_ids():
    """Return a flat list of unique question ids like 'lifestyle_0'."""
    ids = []
    for cat_key, cat in CATEGORIES.items():
        for i in range(len(cat["questions"])):
            ids.append(f"{cat_key}_{i}")
    return ids
