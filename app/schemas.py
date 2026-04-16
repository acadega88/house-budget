from datetime import date
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class ExpenseCreate(BaseModel):
    amount: float
    description: str
    merchant: Optional[str] = None
    date: Optional[date] = None


class ExpenseReview(BaseModel):
    category_name: str


class IncomeCreate(BaseModel):
    month: str
    source_name: str
    amount: float


class CategoryOut(BaseModel):
    id: UUID
    name: str
    display_name_sr: str
    display_name_en: str

    class Config:
        from_attributes = True