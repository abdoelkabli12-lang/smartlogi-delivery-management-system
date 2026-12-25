from fastapi import APIRouter

from app.modules.authentication.router import auth_router
from app.modules.chatbot.router import chatbot_router
from app.modules.clients.router import client_router
from app.modules.couriers.router import courier_router
from app.modules.delivery_history.router import delivery_history_router
from app.modules.parcels.router import parcel_router
from app.modules.recipients.router import recipient_router
from app.modules.zones.router import zone_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(chatbot_router)
api_router.include_router(client_router)
api_router.include_router(courier_router)
api_router.include_router(delivery_history_router)
api_router.include_router(parcel_router)
api_router.include_router(recipient_router)
api_router.include_router(zone_router)