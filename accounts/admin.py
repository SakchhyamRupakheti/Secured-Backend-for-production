from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    ordering = ["email"]

    list_display = [
        "email",
        "username",
        "is_verified",
        "is_active",
        "is_staff",
    ]

    search_fields = ["email", "username"]

    fieldsets = UserAdmin.fieldsets + (
        ("Security Information", {
            "fields": ("is_verified",)
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at")
        }),
    )

    readonly_fields = ["created_at", "updated_at"]

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email",
                "username",
                "password1",
                "password2",
                "is_staff",
                "is_active",
            ),
        }),
    )