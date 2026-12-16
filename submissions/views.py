
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction

from problems.models import Problem
from .models import Submission
from judging.tasks import judge_submission


@login_required
def submit_code(request, problem_id):
    problem = get_object_or_404(
        Problem,
        id=problem_id,
        is_published=True
    )

    if request.method == "POST":
        language = request.POST.get("language")
        source_code = request.POST.get("source_code", "").strip()

        if language not in Submission.Language.values:
            messages.error(request, "Please select a valid language.")

        elif not source_code:
            messages.error(request, "Source code cannot be empty.")

        else:
            submission = Submission.objects.create(
                user=request.user,
                problem=problem,
                language=language,
                source_code=source_code
            )

            # Send submission to Celery after database commit
            transaction.on_commit(
                lambda: judge_submission.delay(submission.id)
            )

            messages.success(
                request,
                "Code submitted successfully! Your submission is being judged."
            )

            return redirect(
                "submissions:submission_detail",
                submission_id=submission.id
            )

    return render(request, "submissions/submit_code.html", {
        "problem": problem,
        "languages": Submission.Language.choices
    })


@login_required
def submission_detail(request, submission_id):
    submission = get_object_or_404(
        Submission,
        id=submission_id,
        user=request.user
    )

    return render(request, "submissions/submission_detail.html", {
        "submission": submission
    })


@login_required
def my_submissions(request):
    submissions = Submission.objects.filter(
        user=request.user
    ).select_related("problem").order_by("-submitted_at")

    return render(request, "submissions/my_submissions.html", {
        "submissions": submissions
    })
