from fastapi import FastAPI
from services.externalapi_client import get_ibov_annual_return, get_selic_annual
from services.utils import annual_to_monthly, RISK_ALLOCATION, normalize_allocation
from schemas.simulate_retirement import RetirementSimulationRequest, EstimateINSSRequest
from collections import defaultdict


app = FastAPI(
    title="API Secundária Simulador Aposentadoria",
    version="1.0.0",
)

@app.post("/simulate-retirement", tags=["Simulation"])
async def simulate_retirement(data: RetirementSimulationRequest):
    
    # aporte mensal
    monthly_contribution = sum(i.amount for i in data.incomes) - \
                           sum(e.amount for e in data.expenses)

    total_months = (data.retirement_age - data.current_age) * 12

    # indicadores
    ibov_annual = await get_ibov_annual_return()
    selic_annual = await get_selic_annual()
    ipca_annual = 0.0446  # valor fixo para simulação (não consegui achar API pública)
    
    rates = {
        "ibov": annual_to_monthly(ibov_annual),
        "selic": annual_to_monthly(selic_annual),
        "ipca": annual_to_monthly(ipca_annual),
    }
    print(rates["ibov"], rates["selic"], rates["ipca"])
    # saldos iniciais
    balances = []
    for item in data.portfolio:
        balances.append({
            "asset": item.asset,
            "type": item.indexer,
            "balance": item.amount
        })

    evolution = [{
        "month": 0,
            "total": sum(i["balance"] for i in balances),
            "by_type": [
                {
                    "asset": i["asset"],
                    "type": i["type"],
                    "balance": i["balance"]
                } for i in balances
            ]
        }
    ]
    
    base_allocation = RISK_ALLOCATION[data.risk_profile]
    
    for month in range(total_months):
        for inv in balances:
            rate = rates[inv["type"]]
            inv["balance"] *= (1 + rate)
            
        positions_by_type = defaultdict(list)
        for inv in balances:
            positions_by_type[inv["type"]].append(inv)
        
        # normaliza pesos caso nao tenha um tipo de investimento
        available_types = set(positions_by_type.keys())
        allocation = normalize_allocation(base_allocation, available_types)
        
        for inv_type, weight in allocation.items():
            if inv_type not in positions_by_type:
                continue
            
            total_for_type = monthly_contribution * weight
            positions = positions_by_type[inv_type]
            per_position = total_for_type / len(positions)

            for inv in positions:
                inv["balance"] += per_position

        evolution.append({
            "month": month + 1,
            "total": sum(i["balance"] for i in balances),
            "by_type": [
                {
                    "asset": i["asset"],
                    "type": i["type"],
                    "balance": i["balance"]
                } for i in balances
            ]
        })

    return evolution
    
    
    # ex: {
    #     {
    #   "current_age": 24,
    #   "retirement_age": 40,
    #   "risk_profile": "moderate",
    #   "portfolio": [
    #     {
    #       "asset": "renda variavel",
    #       "indexer": "ibov",
    #       "amount": 65000
    #     },
    #     {
    #       "asset": "renda fixa",
    #       "indexer": "selic",
    #       "amount": 20000
    #     }
    #   ],
    #   "incomes": [
    #     {
    #       "amount": 5000
    #     }
    #   ],
    #   "expenses": [
    #     {
    #       "amount": 3500
    #     }
    #   ]
    # }

@app.get("/indicators", tags=["Indicators"])
async def get_indicators():
    ibov_return = await get_ibov_annual_return()
    selic_return = await get_selic_annual()
    return {
        "ibov_annual_return": ibov_return,
        "selic_annual_return": selic_return,
        "ipva_annual": 0.0446
    }

@app.post("/estimate-inss", tags=["Simulation"])
def estimate_inss(payload: EstimateINSSRequest):
    """
    Retorna a estimativa do percentual do INSS e o valor da aposentadoria baseado na média salarial e anos contribuídos.
    """
    base = 0.60
    extra_years = max(0, payload.years_contributed - 20)
    extra = extra_years * 0.02

    rate = min(base + extra, 1.0)
    benefit = payload.average_salary * rate

    return {
        "rate": round(rate * 100, 2),
        "estimated_benefit": round(benefit, 2)
    }