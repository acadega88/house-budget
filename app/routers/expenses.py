from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category, Expense
from app.schemas import ExpenseCreate, ExpenseReview
from app.services.categorizer import categorize

router = APIRouter(prefix="/expenses", tags=["expenses"])
templates = Jinja2Templates(directory="templates")


@router.post("")
def create_expense(payload: ExpenseCreate, db: Session = Depends(get_db)):
    expense_date = payload.date or date.today()

    category_name = categorize(payload.description)
    category_id = None
    needs_review = True

    if category_name:
        category = db.query(Category).filter(Category.name == category_name).first()
        if category:
            category_id = category.id
            needs_review = False

    new_expense = Expense(
        date=expense_date,
        amount=payload.amount,
        description=payload.description,
        merchant=payload.merchant,
        source_type="manual",
        category_id=category_id,
        needs_review=needs_review,
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return {"id": str(new_expense.id), "status": "created"}


@router.get("")
def get_expenses(db: Session = Depends(get_db)):
    expenses = db.query(Expense).order_by(Expense.date.desc()).all()

    return [
        {
            "id": str(e.id),
            "date": str(e.date),
            "amount": float(e.amount),
            "description": e.description,
            "merchant": e.merchant,
            "category": e.category.display_name_sr if e.category else None,
            "needs_review": e.needs_review,
        }
        for e in expenses
    ]


@router.get("/needs-review")
def get_needs_review(db: Session = Depends(get_db)):
    expenses = db.query(Expense).filter(Expense.needs_review.is_(True)).all()

    return [
        {
            "id": str(e.id),
            "date": str(e.date),
            "amount": float(e.amount),
            "description": e.description,
            "merchant": e.merchant,
            "category": e.category.display_name_sr if e.category else None,
            "needs_review": e.needs_review,
        }
        for e in expenses
    ]


@router.patch("/{expense_id}/review")
def review_expense(expense_id: UUID, payload: ExpenseReview, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    category = db.query(Category).filter(Category.name == payload.category_name).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    expense.category_id = category.id
    expense.needs_review = False

    db.commit()
    db.refresh(expense)

    return {"status": "reviewed", "expense_id": str(expense.id)}


@router.get("/page")
def expenses_page(request: Request, db: Session = Depends(get_db)):
    expenses = db.query(Expense).order_by(Expense.date.desc()).all()

    expense_rows = [
        {
            "id": str(e.id),
            "date": str(e.date),
            "amount": float(e.amount),
            "description": e.description,
            "merchant": e.merchant,
            "category": e.category.display_name_sr if e.category else None,
            "needs_review": e.needs_review,
        }
        for e in expenses
    ]

    return templates.TemplateResponse(
        request=request,
        name="expenses.html",
        context={"request": request, "expenses": expense_rows},
    )


@router.post("/page")
def create_expense_from_form(
    amount: float = Form(...),
    description: str = Form(...),
    merchant: str | None = Form(None),
    date_value: str | None = Form(None),
    db: Session = Depends(get_db),
):
    expense_date = date.today()

    if date_value:
        expense_date = date.fromisoformat(date_value)

    category_name = categorize(description)
    category_id = None
    needs_review = True

    if category_name:
        category = db.query(Category).filter(Category.name == category_name).first()
        if category:
            category_id = category.id
            needs_review = False

    new_expense = Expense(
        date=expense_date,
        amount=amount,
        description=description,
        merchant=merchant,
        source_type="manual",
        category_id=category_id,
        needs_review=needs_review,
    )

    db.add(new_expense)
    db.commit()

    return RedirectResponse(url="/expenses/page", status_code=303)


@router.get("/needs-review/page")
def needs_review_page(request: Request, db: Session = Depends(get_db)):
    expenses = db.query(Expense).filter(Expense.needs_review.is_(True)).all()

    expense_rows = [
        {
            "id": str(e.id),
            "date": str(e.date),
            "amount": float(e.amount),
            "description": e.description,
            "merchant": e.merchant,
            "category": e.category.display_name_sr if e.category else None,
            "needs_review": e.needs_review,
        }
        for e in expenses
    ]

    categories = db.query(Category).order_by(Category.display_name_sr).all()

    category_list = [
        {
            "name": c.name,
            "display_name_sr": c.display_name_sr,
        }
        for c in categories
    ]

    return templates.TemplateResponse(
        request=request,
        name="needs_review.html",
        context={"request": request, "expenses": expense_rows, "categories": category_list},
    )


@router.post("/{expense_id}/review-form")
def review_expense_from_form(
    expense_id: UUID,
    category_name: str = Form(...),
    db: Session = Depends(get_db),
):
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    category = db.query(Category).filter(Category.name == category_name).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    expense.category_id = category.id
    expense.needs_review = False

    db.commit()

    return RedirectResponse(url="/expenses/needs-review/page", status_code=303)