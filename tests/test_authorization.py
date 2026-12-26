from types import SimpleNamespace

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

from app.core.dependencies import get_current_user, get_db
from app.modules.authentication.models import UserRole
from app.modules.parcels.router import _require_parcel_access
from app.modules.zones.router import zone_router


def test_non_manager_cannot_read_zones() -> None:
    app = FastAPI()
    app.include_router(zone_router)
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(
        id=7,
        role=UserRole.RECIPIENT,
    )
    app.dependency_overrides[get_db] = lambda: object()

    with TestClient(app) as client:
        response = client.get("/zones/")

    assert response.status_code == 403


def test_courier_can_access_only_assigned_parcels() -> None:
    parcel = SimpleNamespace(
        client=SimpleNamespace(user_id=3),
        courier=SimpleNamespace(user_id=7),
        recipient=SimpleNamespace(user_id=9),
    )

    _require_parcel_access(
        SimpleNamespace(id=7, role=UserRole.COURIER),
        parcel,
    )

    with pytest.raises(HTTPException) as error:
        _require_parcel_access(
            SimpleNamespace(id=8, role=UserRole.COURIER),
            parcel,
        )

    assert error.value.status_code == 403
