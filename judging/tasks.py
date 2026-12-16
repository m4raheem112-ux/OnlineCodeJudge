
from celery import shared_task
from submissions.models import Submission
from .engine import execute_submission


@shared_task
def judge_submission(submission_id):
    try:
        submission = Submission.objects.select_related(
            "problem"
        ).get(id=submission_id)

        execute_submission(submission)

    except Submission.DoesNotExist:
        return "Submission not found"
