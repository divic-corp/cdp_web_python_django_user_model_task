from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from accounts.forms import SignUpForm, UserChangeForm
from accounts.models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    add_form = SignUpForm
    form = UserChangeForm
    list_display = ("username", "display_name", "email", "is_staff")
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("Profile", {"fields": ("display_name",)}),
    )
    add_fieldsets = DjangoUserAdmin.add_fieldsets + (
        ("Profile", {"fields": ("display_name", "email")}),
    )
