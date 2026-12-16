
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils.text import slugify
from django.db import transaction

from .models import Problem
from .forms import ProblemForm, TestCaseFormSet
from accounts.decorators import role_required


def problem_list(request):
    problems = Problem.objects.filter(
        is_published=True
    ).order_by("created_at")

    return render(request, "problems/problem_list.html", {
        "problems": problems
    })


def problem_detail(request, slug):
    problem = get_object_or_404(
        Problem,
        slug=slug,
        is_published=True
    )

    sample_test_cases = problem.test_cases.filter(
        is_sample=True
    )

    return render(request, "problems/problem_detail.html", {
        "problem": problem,
        "sample_test_cases": sample_test_cases
    })


@role_required("ADMIN", "TEACHER")
def create_problem(request):

    if request.method == "POST":
        form = ProblemForm(request.POST)
        formset = TestCaseFormSet(request.POST)

        if form.is_valid() and formset.is_valid():

            valid_test_cases = [
                case for case in formset.cleaned_data
                if case
                and not case.get("DELETE", False)
                and case.get("expected_output")
            ]

            has_sample = any(
                case.get("is_sample", False)
                for case in valid_test_cases
            )

            if not valid_test_cases:
                messages.error(
                    request,
                    "Please add at least one test case."
                )

            elif not has_sample:
                messages.error(
                    request,
                    "Please mark at least one test case as sample."
                )

            else:
                with transaction.atomic():

                    problem = form.save(commit=False)

                    base_slug = slugify(problem.title) or "problem"
                    slug = base_slug
                    counter = 1

                    while Problem.objects.filter(slug=slug).exists():
                        slug = f"{base_slug}-{counter}"
                        counter += 1

                    problem.slug = slug
                    problem.created_by = request.user
                    problem.is_published = False
                    problem.save()

                    formset.instance = problem
                    formset.save()

                messages.success(
                    request,
                    "Problem and test cases created successfully!"
                )

                return redirect("problems:problem_list")

        else:
            messages.error(
                request,
                "Please correct the errors in the form."
            )

    else:
        form = ProblemForm()
        formset = TestCaseFormSet()

    return render(request, "problems/create_problem.html", {
        "form": form,
        "formset": formset,
        "difficulties": Problem.Difficulty.choices
    })
