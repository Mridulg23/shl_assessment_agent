OFFTOPIC_KEYWORDS = [
    "salary",
    "legal",
    "lawsuit",
    "politics",
    "medical",
    "aws certification",
]


def is_offtopic(text: str):
    text = text.lower()

    for word in OFFTOPIC_KEYWORDS:
        if word in text:
            return True

    return False