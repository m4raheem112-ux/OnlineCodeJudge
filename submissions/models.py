
from django.db import models
from django.conf import settings
from problems.models import Problem


class Submission(models.Model):

    class Language(models.TextChoices):
        PYTHON = "PYTHON", "Python"
        CPP = "CPP", "C++"
        JAVA = "JAVA", "Java"

    class Verdict(models.TextChoices):
        PENDING = "PENDING", "Pending"
        RUNNING = "RUNNING", "Running"
        ACCEPTED = "ACCEPTED", "Accepted"
        WRONG_ANSWER = "WRONG_ANSWER", "Wrong Answer"
        COMPILE_ERROR = "COMPILE_ERROR", "Compilation Error"
        RUNTIME_ERROR = "RUNTIME_ERROR", "Runtime Error"
        TIME_LIMIT = "TIME_LIMIT", "Time Limit Exceeded"
        INTERNAL_ERROR = "INTERNAL_ERROR", "Internal Error"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    problem = models.ForeignKey(
        Problem,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    language = models.CharField(
        max_length=10,
        choices=Language.choices
    )

    source_code = models.TextField()

    verdict = models.CharField(
        max_length=20,
        choices=Verdict.choices,
        default=Verdict.PENDING
    )

    execution_time = models.FloatField(null=True, blank=True)

    memory_used = models.FloatField(null=True, blank=True)

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.problem.title} - {self.verdict}"
