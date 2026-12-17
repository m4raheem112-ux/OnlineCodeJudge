
from django.contrib import admin
from .models import Problem, TestCase


class TestCaseInline(admin.TabularInline):
    model = TestCase
    extra = 1


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "difficulty",
        "time_limit",
        "memory_limit",
        "is_published",
        "created_at",
    )

    list_filter = ("difficulty", "is_published")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}

    inlines = [TestCaseInline]

    readonly_fields = ("created_at", "updated_at")

    def save_model(self, request, obj, form, change):
        if not obj.created_by_id:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = ("problem", "is_sample", "points")
    list_filter = ("is_sample",)
    search_fields = ("problem__title",)

    list_select_related = ("problem",)
    autocomplete_fields = ("problem",)
    ordering = ("problem__title", "is_sample")
    list_per_page = 25
