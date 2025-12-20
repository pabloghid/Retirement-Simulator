def annual_to_monthly(rate_annual: float) -> float:
    return (1 + rate_annual) ** (1/12) - 1

RISK_ALLOCATION = {
    "conservative": {
        "selic": 0.7,
        "ipca": 0.2,
        "ibov": 0.1,
    },
    "moderate": {
        "selic": 0.4,
        "ipca": 0.3,
        "ibov": 0.3,
    },
    "aggressive": {
        "selic": 0.15,
        "ipca": 0.15,
        "ibov": 0.7,
    }
}

def normalize_allocation(allocation: dict, available_types: set):
    filtered = {
        k: v for k, v in allocation.items() if k in available_types
    }

    total_weight = sum(filtered.values())
    if total_weight == 0:
        return {}

    return {k: v / total_weight for k, v in filtered.items()}
