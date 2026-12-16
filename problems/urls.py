
from django.urls import path
from . import views

app_name = "problems"

urlpatterns = [
    path("", views.problem_list, name="problem_list"),

    path(
        "create/",
        views.create_problem,
        name="create_problem"
    ),

    path(
        "<slug:slug>/",
        views.problem_detail,
        name="problem_detail"
    ),
]
