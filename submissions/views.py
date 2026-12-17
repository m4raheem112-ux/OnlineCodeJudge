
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
    ).select_related("problem")

    search_query = request.GET.get("search", "").strip()
    language = request.GET.get("language", "").strip()
    verdict = request.GET.get("verdict", "").strip()
    sort_by = request.GET.get("sort", "newest")

    if search_query:
        submissions = submissions.filter(
            problem__title__icontains=search_query
        )

    valid_languages = [
        choice[0] for choice in Submission.Language.choices
    ]

    valid_verdicts = [
        choice[0] for choice in Submission.Verdict.choices
    ]

    if language in valid_languages:
        submissions = submissions.filter(language=language)
    else:
        language = ""

    if verdict in valid_verdicts:
        submissions = submissions.filter(verdict=verdict)
    else:
        verdict = ""

    sort_options = {
        "newest": "-submitted_at",
        "oldest": "submitted_at",
    }

    if sort_by not in sort_options:
        sort_by = "newest"

    submissions = submissions.order_by(sort_options[sort_by])

    context = {
        "submissions": submissions,
        "search_query": search_query,
        "selected_language": language,
        "selected_verdict": verdict,
        "selected_sort": sort_by,
        "languages": Submission.Language.choices,
        "verdicts": Submission.Verdict.choices,
    }

    return render(
        request,
        "submissions/my_submissions.html",
        context
    )
