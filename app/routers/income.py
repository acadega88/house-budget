from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Income
from app.schemas import IncomeCreate

router = APIRouter(prefix="/income", tags=["income"])


@router.post("")
def create_income(payload: IncomeCreate, db: Session = Depends(get_db)):
    entry = Income(
        month=payload.month,
        source_name=payload.source_name,
        amount=payload.amount,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)

    return {"id": str(entry.id), "status": "created"}


@router.get("")
def get_income(db: Session = Depends(get_db)):
    items = db.query(Income).order_by(Income.month.desc()).all()

    return [
        {
            "id": str(i.id),
            "month": i.month,
            "source_name": i.source_name,
            "amount": float(i.amount),
        }
        for i in items
    ]