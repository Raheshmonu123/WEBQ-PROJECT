from django.contrib import admin
from .models import (
    University,
    ApplicationField,
    ApplicationSubmission,
    ApplicationFieldValue
)


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'location', 'created_at']
    search_fields = ['name', 'location']
    readonly_fields = ['created_at']


@admin.register(ApplicationField)
class ApplicationFieldAdmin(admin.ModelAdmin):
    list_display = ['id', 'university', 'label', 'field_type', 'is_required', 'order']
    list_filter = ['university', 'field_type', 'is_required']
    search_fields = ['label', 'field_name']
    ordering = ['university', 'order']


@admin.register(ApplicationSubmission)
class ApplicationSubmissionAdmin(admin.ModelAdmin):
    list_display = ['id', 'university', 'submitted_at']
    list_filter = ['university', 'submitted_at']
    readonly_fields = ['submitted_at']
    search_fields = ['university__name']


@admin.register(ApplicationFieldValue)
class ApplicationFieldValueAdmin(admin.ModelAdmin):
    list_display = ['id', 'submission', 'application_field', 'value']
    list_filter = ['application_field__university']
    search_fields = ['submission__id', 'application_field__label']
    readonly_fields = ['submission', 'application_field']
