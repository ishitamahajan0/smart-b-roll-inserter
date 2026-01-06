

SEMANTIC_MAP = {
    "hygiene": ["hygiene", "open food", "dirty"],
    "takeaway": ["takeaway", "delivery", "pack"],
    "clean": ["clean", "fresh", "home"],
    "cafe": ["cafe", "restaurant"],
    "healthy": ["healthy", "fruits", "water"]
}

BROLL_MAP = {
    "hygiene": "broll_3",
    "takeaway": "broll_2",
    "clean": "broll_4",
    "cafe": "broll_5",
    "healthy": "broll_6"
}

def semantic_match(text: str):
    """
    Returns best matching B-roll ID based on semantic meaning
    """
    text = text.lower()

    for concept, keywords in SEMANTIC_MAP.items():
        for word in keywords:
            if word in text:
                return {
                    "broll_id": BROLL_MAP[concept],
                    "confidence": 0.85,
                    "concept": concept
                }

    return None
