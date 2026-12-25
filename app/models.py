from app.modules.authentication.models import User, UserRole
from app.modules.clients.models import Client
from app.modules.couriers.models import Courier
from app.modules.delivery_history.models import DeliveryHistory
from app.modules.parcels.models import Parcel, ParcelPriority, ParcelStatus
from app.modules.recipients.models import Recipient
from app.modules.zones.models import Zone

__all__ = [
    "Client",
    "Courier",
    "DeliveryHistory",
    "Parcel",
    "ParcelPriority",
    "ParcelStatus",
    "Recipient",
    "User",
    "UserRole",
    "Zone",
]