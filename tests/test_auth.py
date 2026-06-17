"""Tests for authentication endpoints"""
import pytest
from fastapi.testclient import TestClient


def test_register_user_rejects_role_field(client, sample_user):
    """Ensure registration rejects a client-supplied role field."""
    sample_user_with_role = sample_user.copy()
    sample_user_with_role["role"] = "admin"

    response = client.post(
        "/auth/register",
        json=sample_user_with_role
    )

    assert response.status_code == 422
    error_detail = response.json().get("detail")
    assert isinstance(error_detail, list)
    assert any(
        err.get("loc") and err["loc"][-1] == "role"
        and err.get("type") == "value_error.extra"
        for err in error_detail
    )


def test_login_user():
    """Test user login endpoint."""
    pass


def test_forgot_password():
    """Test forgot password endpoint."""
    pass


def test_reset_password():
    """Test reset password endpoint."""
    pass

