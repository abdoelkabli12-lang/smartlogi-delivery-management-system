from datetime import timedelta
from types import SimpleNamespace

import jwt
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import SecretStr

from app.core import security
from app.core.config import settings
from app.core.dependencies import get_db
from app.modules.authentication import service
from app.modules.authentication.models import UserRole
from app.modules.authentication.router import auth_router


def test_access_token_round_trips_subject(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        settings,
        "JWT_SECRET_KEY",
        SecretStr("test-secret-key-with-at-least-32-characters"),
    )

    token = security.create_access_token(subject="42")

    assert security.decode_access_token(token) == "42"


def test_decode_rejects_expired_access_token(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        settings,
        "JWT_SECRET_KEY",
        SecretStr("test-secret-key-with-at-least-32-characters"),
    )
    token = security.create_access_token(
        subject="42",
        expires_delta=timedelta(seconds=-1),
    )

    with pytest.raises(jwt.ExpiredSignatureError):
        security.decode_access_token(token)


def test_decode_rejects_token_signed_with_another_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        settings,
        "JWT_SECRET_KEY",
        SecretStr("test-secret-key-with-at-least-32-characters"),
    )
    token = security.create_access_token(subject="42")
    monkeypatch.setattr(
        settings,
        "JWT_SECRET_KEY",
        SecretStr("another-test-secret-with-at-least-32-characters"),
    )

    with pytest.raises(jwt.InvalidTokenError):
        security.decode_access_token(token)


def test_login_token_authenticates_me_endpoint(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        settings,
        "JWT_SECRET_KEY",
        SecretStr("test-secret-key-with-at-least-32-characters"),
    )
    user = SimpleNamespace(
        id=42,
        full_name="Test User",
        email="test@example.com",
        role=UserRole.SENDER,
        is_active=True,
    )
    monkeypatch.setattr(
        service,
        "login_user",
        lambda _db, _email, _password: user,
    )

    class FakeSession:
        def scalar(self, _statement: object) -> SimpleNamespace:
            return user

    app = FastAPI()
    app.include_router(auth_router)
    monkeypatch.setitem(
        app.dependency_overrides,
        get_db,
        lambda: FakeSession(),
    )

    with TestClient(app) as client:
        login_response = client.post(
            "/auth/login",
            json={"email": "test@example.com", "password": "password"},
        )
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]

        me_response = client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert me_response.status_code == 200
        assert me_response.json()["id"] == 42

        invalid_response = client.get(
            "/auth/me",
            headers={"Authorization": "Bearer invalid-token"},
        )
        assert invalid_response.status_code == 401
        assert invalid_response.headers["www-authenticate"] == "Bearer"
