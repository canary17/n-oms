from fastapi import APIRouter

router = APIRouter(
    prefix="/api",
    tags=["orders"]
)
@router.get("/orders")
def get_orders():
    return [
        {"orderId": 1, "amount": 10000},
        {"orderId": 2, "amount": 25000},
    ]