from pydantic import BaseModel
from typing import List

class PortfolioItem(BaseModel):
    asset: str
    indexer: str
    amount: float

class Income(BaseModel):
    amount: float

class Expense(BaseModel):
    amount: float

class RetirementSimulationRequest(BaseModel):
    current_age: int
    retirement_age: int
    risk_profile: str
    portfolio: List[PortfolioItem]
    incomes: List[Income]
    expenses: List[Expense]
    

class EstimateINSSRequest(BaseModel):
    average_salary: float
    years_contributed: int


class GoalSeekerRequest(BaseModel):
    current_age: int
    retirement_age: int
    risk_profile: str
    target_amount: float
    portfolio: list[PortfolioItem]
    incomes: list[Income]
    expenses: list[Expense]
    
class RealValueRequest(BaseModel):
    current_value: float
    years: int