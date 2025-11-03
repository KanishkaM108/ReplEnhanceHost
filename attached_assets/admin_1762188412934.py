# main/admin.py
from django.contrib import admin
from .models import Applicant, Property

@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    list_display = (
        "full_name", "email", "phone", "experience_years",
        "preferred_role", "location", "reg_payment_status", "created_at",
    )
    list_filter = ("reg_payment_status", "preferred_role", "location", "experience_years", "created_at")
    search_fields = ("full_name", "email", "phone", "skills", "preferred_role", "location")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "city", "price", "bedrooms", "bathrooms", "area_sqft", "created_at")
    list_filter = ("city", "bedrooms", "bathrooms", "created_at")
    search_fields = ("title", "city", "description")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
