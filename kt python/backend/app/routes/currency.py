from fastapi import APIRouter

router = APIRouter()

RATES = {
    "USD/RUB": 90.50,
    "EUR/RUB": 98.20,
    "BTC/USD": 65000.00
}

@router.get("/rates")
async def get_rates():
    return RATES

@router.get("/rates/{pair}")
async def get_pair(pair: str):
    if pair in RATES:
        return {"pair": pair, "rate": RATES[pair]}
    return {"error": "Not found"}