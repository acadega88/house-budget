from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Income
from app.schemas import IncomeCreate

router = APIRouter(prefix="/income", tags=["income"])
templates = Jinja2Templates(directory="templates")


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


@router.get("/page")
def income_page(request: Request, db: Session = Depends(get_db)):
    incomes = get_income(db)

    return templates.TemplateResponse(
        request=request,
        name="income.html",
        context={"request": request, "incomes": incomes},
    )


@router.post("/page")
def create_income_from_form(
    month: str = Form(...),
    source_name: str = Form(...),
    amount: float = Form(...),
    db: Session = Depends(get_db),
):
    entry = Income(
        month=month,
        source_name=source_name,
        amount=amount,
    )
    db.add(entry)
    db.commit()

    return RedirectResponse(url="/income/page", status_code=303)