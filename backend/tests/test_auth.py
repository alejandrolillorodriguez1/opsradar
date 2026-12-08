import pytest
from sqlalchemy import select

from app.core.security import verify_password
from app.models.user import User


def test_create_user(client, db_session):
    password = "Example password for testing"

    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Acme",
            "email": "acme@example.com",
            "password": password,
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Acme"
    assert data["email"] == "acme@example.com"
    assert data["is_active"] is True
    assert "password" not in data
    assert "hashed_password" not in data

    # Comprobamos lo guardado directamente en la base de pruebas.
    user = db_session.scalar(
        select(User).where(User.email == "acme@example.com")
    )

    assert user is not None
    assert user.id == data["id"]
    assert user.hashed_password != password
    assert verify_password(password, user.hashed_password)


def test_register_rejects_duplicate_email(client):
    payload = {
        "name": "Acme",
        "email": "acme@example.com",
        "password": "Example password for testing",
    }

    first_response = client.post(
        "/api/v1/auth/register",
        json=payload,
    )
    assert first_response.status_code == 201

    second_response = client.post(
        "/api/v1/auth/register",
        json=payload,
    )

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Email already registered"


def test_register_normalizes_email(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Acme",
            "email": "ACME@example.com",
            "password": "Example password for testing",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "acme@example.com"

    duplicate = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Another user",
            "email": "acme@example.com",
            "password": "Another password for testing",
        },
    )

    assert duplicate.status_code == 409


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("email", "invalid-email"),
        ("password", "short"),
        ("name", "   "),
    ],
)
def test_register_rejects_invalid_data(client, field, value):
    payload = {
        "name": "Acme",
        "email": "acme@example.com",
        "password": "Example password for testing",
    }
    payload[field] = value

    response = client.post(
        "/api/v1/auth/register",
        json=payload,
    )

    assert response.status_code == 422