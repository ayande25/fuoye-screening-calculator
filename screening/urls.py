from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("course-subjects/<int:course_id>/", views.course_subjects, name="course_subjects"),
]