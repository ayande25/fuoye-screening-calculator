from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.course_checker,
        name="checker"
    ),

    path(
        "requirements/<int:course_id>/",
        views.course_requirements,
        name="course_requirements"
    ),

    path(
        "robots.txt",
        views.robots_txt,
        name="robots_txt"
    ),
]