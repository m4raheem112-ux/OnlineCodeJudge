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
