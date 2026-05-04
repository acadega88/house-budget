CATEGORY_KEYWORDS = {
    "groceries": [
        "hleb",
        "mleko",
        "jogurt",
        "sir",
        "jaja",
        "banana",
        "jabuka",
        "krompir",
        "luk",
        "paradajz",
        "kupus",
        "meso",
        "riba",
    ],
    "household": [
        "deterdzent",
        "detergent",
        "prasak",
        "omeksivac",
        "ubrusi",
        "toalet papir",
        "sundjer",
        "sapun",
        "pasta za zube",
        "sampon",
    ],
    "coffee": [
        "kafa",
        "nes",
        "cappuccino",
        "espresso",
    ],
    "hobbies": [
        "igracka",
        "sminka",
        "sekira",
        "knjiga",
        "film",
        "muzika",
    ],
    "shopping": [
        "majica",
        "pantalone",
        "cipele",
        "torba",
    ],
    "restaurants": [
        "restoran",
        "pica",
        "pizza",
        "hamburger",
    ],
}


def categorize(description: str) -> str | None:
    text = description.lower().strip()

    for category_name, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return category_name

    return None