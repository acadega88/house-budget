from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("")
def list_categories(db: Session = Depends(get_db)):
    categories = db.query(Category).order_by(Category.display_name_sr).all()

    return [
        {
            "id": str(c.id),
            "name": c.name,
            "display_name_sr": c.display_name_sr,
            "display_name_en": c.display_name_en,
        }
        for c in categories
    ]