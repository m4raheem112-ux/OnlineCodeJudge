from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):

    fieldsets = BaseUserAdmin.fieldsets + (
        ("Additional Information", {
            "fields": ("role", "is_email_verified")
        }),
    )

    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        (None, {
            "fields": ("email", "role", "is_email_verified")
        }),
    )

    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "role",
        "is_staff",
        "is_email_verified",
    )