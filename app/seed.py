from app.database import SessionLocal
from app.models import Category

CATEGORIES = [
    {"name": "groceries", "display_name_sr": "Namirnice", "display_name_en": "Groceries"},
    {"name": "household", "display_name_sr": "Kućne potrepštine", "display_name_en": "Household"},
    {"name": "healthcare", "display_name_sr": "Zdravlje", "display_name_en": "Healthcare"},
    {"name": "housing", "display_name_sr": "Stanovanje", "display_name_en": "Housing"},
    {"name": "utilities", "display_name_sr": "Računi", "display_name_en": "Utilities"},
    {"name": "transport", "display_name_sr": "Prevoz", "display_name_en": "Transport"},
    {"name": "restaurants", "display_name_sr": "Restorani", "display_name_en": "Restaurants"},
    {"name": "delivery", "display_name_sr": "Dostava", "display_name_en": "Delivery"},
    {"name": "coffee", "display_name_sr": "Kafa", "display_name_en": "Coffee"},
    {"name": "shopping", "display_name_sr": "Kupovina", "display_name_en": "Shopping"},
    {"name": "hobbies", "display_name_sr": "Hobi / sitnice", "display_name_en": "Hobbies"},
    {"name": "subscriptions", "display_name_sr": "Pretplate", "display_name_en": "Subscriptions"},
    {"name": "entertainment", "display_name_sr": "Zabava", "display_name_en": "Entertainment"},
    {"name": "car_loan", "display_name_sr": "Auto kredit", "display_name_en": "Car Loan"},
    {"name": "credit_card", "display_name_sr": "Kreditna kartica", "display_name_en": "Credit Card"},
    {"name": "savings", "display_name_sr": "Štednja", "display_name_en": "Savings"},
    {"name": "investments", "display_name_sr": "Investicije", "display_name_en": "Investments"},
    {"name": "giving", "display_name_sr": "Davanja i pokloni", "display_name_en": "Giving"},
    {"name": "other", "display_name_sr": "Ostalo", "display_name_en": "Other"},
]


def seed_categories():
    db = SessionLocal()

    for item in CATEGORIES:
        existing = db.query(Category).filter(Category.name == item["name"]).first()
        if not existing:
            db.add(Category(**item))

    db.commit()
    db.close()