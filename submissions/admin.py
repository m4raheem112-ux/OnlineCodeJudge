from django.contrib import admin
from .models import Submission


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "problem",
        "language",
        "verdict",
        "submitted_at",
    )

    list_filter = (
        "language",
        "verdict",
        "submitted_at",
    )

    search_fields = (
        "user__username",
        "problem__title",
    )

    readonly_fields = (
        "submitted_at",
        "execution_time",
        "memory_used",
    )