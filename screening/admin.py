from django.contrib import admin
from .models import Faculty, Subject, Course, CourseRequirement


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "faculty", "last_cutoff")
    list_filter = ("faculty",)
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(CourseRequirement)
class CourseRequirementAdmin(admin.ModelAdmin):
    list_display = (
        "course",
        "subject",
        "is_compulsory",
        "order",
    )

    list_filter = (
        "course",
        "is_compulsory",
    )

    search_fields = (
        "course__name",
        "subject__name",
    )

    filter_horizontal = (
        "alternative_subjects",
    )

    ordering = (
        "course",
        "order",
    )