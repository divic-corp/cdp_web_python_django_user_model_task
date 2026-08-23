from io import StringIO

import pytest
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.management import call_command

from accounts.admin import UserAdmin
from accounts.forms import SignUpForm
from orders.models import Order

pytestmark = pytest.mark.django_db


def test_active_user_model_preserves_standard_authentication():
    User = get_user_model()

    assert User._meta.label == "accounts.User"
    assert User.USERNAME_FIELD == "username"
    assert User._meta.get_field("display_name").blank is False
    assert User._meta.get_field("email").unique is True


def test_signup_form_creates_user_with_hashed_password():
    form = SignUpForm(
        data={
            "username": "sato",
            "display_name": "佐藤",
            "email": "sato@example.com",
            "password1": "Dpro-local-password-2026",
            "password2": "Dpro-local-password-2026",
        }
    )

    assert form.is_valid(), form.errors
    user = form.save()
    assert user.check_password("Dpro-local-password-2026")
    assert user.password != "Dpro-local-password-2026"


def test_signup_form_rejects_duplicate_email():
    User = get_user_model()
    User.objects.create_user(
        username="existing",
        display_name="既存利用者",
        email="duplicate@example.com",
        password="Dpro-local-password-2026",
    )
    form = SignUpForm(
        data={
            "username": "new-user",
            "display_name": "新規利用者",
            "email": "duplicate@example.com",
            "password1": "Dpro-local-password-2026",
            "password2": "Dpro-local-password-2026",
        }
    )

    assert form.is_valid() is False
    assert "email" in form.errors


def test_order_references_the_active_user_model():
    remote_model = Order._meta.get_field("customer").remote_field.model

    assert remote_model is get_user_model()


def test_user_admin_identifies_account_fields():
    model_admin = admin.site._registry[get_user_model()]

    assert isinstance(model_admin, UserAdmin)
    assert model_admin.list_display == (
        "username",
        "display_name",
        "email",
        "is_staff",
    )


def test_user_model_report_shows_active_contract():
    output = StringIO()

    call_command("user_model_report", stdout=output)

    assert output.getvalue().splitlines() == [
        "active model: accounts.User",
        "username field: username",
        "password verified: True",
        "order customer: 佐藤",
    ]
