from .user_router import router as user_router
from .orders_router import router as orders_router

all_routers = [
    user_router,
    orders_router,
]