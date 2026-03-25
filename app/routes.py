from app.database import SessionLocal
from app.models import Expense, Category
from datetime import date
from fastapi import APIRouter
from pydantic import BaseModel
from uuid import UUID
from sqlalchemy import func 

router = APIRouter()

class ExpenseCreate(BaseModel):
    date: date
    amount: float
    description: str
    category_id: UUID

@router.get("/")
def read_root():
    return {"message": "House Budget API is running"}

@router.post("/expenses")
def create_expense(expense: ExpenseCreate):
    db = SessionLocal()

    new_expense = Expense(
        date=expense.date,
        amount=expense.amount,
        description=expense.description,
        category_id=expense.category_id,
        source_type="manual"
    )

    db.add(new_expense)
    db.commit()
    db.close()

    return {"status": "expense created"}

@router.get("/expenses")
def get_expenses():
    db = SessionLocal()

    expenses = db.query(Expense).all()

    result = []
    for e in expenses:
        item = {
            "id": str(e.id),
            "date": str(e.date),
            "amount": float(e.amount),
            "description": e.description,
            "category": e.category.display_name_sr
        }
        result.append(item)

    db.close()

    return result

@router.get("/expenses/summary-by-category")
def summary_by_category():
    db = SessionLocal()

    rows = (
        db.query(
            Category.display_name_sr,
            func.sum(Expense.amount)
        )
        .join(Expense, Expense.category_id == Category.id)
        .group_by(Category.display_name_sr)
        .all()
    )

    result = []
    for row in rows:
        result.append({
            "category": row[0],
            "total": float(row[1])
        })

    db.close

    return result