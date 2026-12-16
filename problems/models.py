
from django.db import models
from django.conf import settings


class Problem(models.Model):

    class Difficulty(models.TextChoices):
        EASY = "EASY", "Easy"
        MEDIUM = "MEDIUM", "Medium"
        HARD = "HARD", "Hard"

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=220)

    description = models.TextField()
    input_format = models.TextField()
    output_format = models.TextField()
    constraints = models.TextField(blank=True)

    difficulty = models.CharField(
        max_length=10,
        choices=Difficulty.choices,
        default=Difficulty.EASY
    )

    time_limit = models.PositiveIntegerField(default=2)
    memory_limit = models.PositiveIntegerField(default=256)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_problems"
    )

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class TestCase(models.Model):

    problem = models.ForeignKey(
        Problem,
        on_delete=models.CASCADE,
        related_name="test_cases"
    )

    input_data = models.TextField(blank=True)
    expected_output = models.TextField()

    is_sample = models.BooleanField(default=False)
    points = models.PositiveIntegerField(default=10)

    def __str__(self):
        return f"Test Case for {self.problem.title}"
