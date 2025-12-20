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
    age: int
    contribution_years: int
    monthly_contribution: float
    

class GoalSeekerRequest(BaseModel):
    current_age: int
    target_age: int
    risk_profile: str
    target_amount: float
    portfolio: list[PortfolioItem]