from django.urls import path
from . import views

app_name = "submissions"

urlpatterns = [
    path(
        "problem/<int:problem_id>/submit/",
        views.submit_code,
        name="submit_code"
    ),

    path(
        "<int:submission_id>/",
        views.submission_detail,
        name="submission_detail"
    ),

    path(
        "my-submissions/",
        views.my_submissions,
        name="my_submissions"
    ),
]