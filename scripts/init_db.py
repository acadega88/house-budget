from app.database import Base, engine
from app.seed import seed_categories

Base.metadata.create_all(bind=engine)
seed_categories()

print("Database initialized and categories seeded.")