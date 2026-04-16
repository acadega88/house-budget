CATEGORY_KEYWORDS = {
    "groceries": [
        "hleb",
        "mleko",
        "jogurt",
        "sir",
        "jaja",
        "banana",
        "jabuka",
    ],
    "household": [
        "deterdzent",
        "detergent",
        "prasak",
        "omeksivac",
        "ubrusi",
        "toalet papir",
        "sundjer",
    ],
    "coffee": [
        "kafa",
        "nes",
    ],
    "hobbies": [
        "igracka",
        "sminka",
        "sekira",
    ],
}


def categorize(description: str) -> str | None:
    text = description.lower().strip()

    for category_name, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return category_name

    return None