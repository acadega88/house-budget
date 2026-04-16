from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category, Expense, Income

router = APIRouter(prefix="/summary", tags=["summary"])


@router.get("/by-category")
def summary_by_category(db: Session = Depends(get_db)):
    rows = (
        db.query(Category.display_name_sr, func.sum(Expense.amount))
        .join(Expense, Expense.category_id == Category.id)
        .group_by(Category.display_name_sr)
        .all()
    )

    return [{"category": row[0], "total": float(row[1])} for row in rows]


@router.get("/by-merchant-category")
def summary_by_merchant_category(db: Session = Depends(get_db)):
    rows = (
        db.query(Expense.merchant, Category.display_name_sr, func.sum(Expense.amount))
        .outerjoin(Category, Expense.category_id == Category.id)
        .group_by(Expense.merchant, Category.display_name_sr)
        .all()
    )

    return [
        {
            "merchant": row[0],
            "category": row[1] if row[1] else "Needs review",
            "total": float(row[2]),
        }
        for row in rows
    ]


@router.get("/monthly")
def monthly_summary(month: str, db: Session = Depends(get_db)):
    income_total = (
        db.query(func.coalesce(func.sum(Income.amount), 0))
        .filter(Income.month == month)
        .scalar()
    )

    expense_total = (
        db.query(func.coalesce(func.sum(Expense.amount), 0))
        .filter(func.to_char(Expense.date, "YYYY-MM") == month)
        .scalar()
    )

    return {
        "month": month,
        "income_total": float(income_total),
        "expense_total": float(expense_total),
        "remaining": float(income_total) - float(expense_total),
    }