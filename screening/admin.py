from django.contrib import admin

from .models import (
    Faculty,
    Subject,
    Course,
    RequirementGroup,
    RequirementSubject,
)


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = (
        "name",
    )



@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = (
        "name",
    )



@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "faculty",
        "last_cutoff",
    )



class RequirementSubjectInline(admin.TabularInline):
    model = RequirementSubject
    extra = 1



@admin.register(RequirementGroup)
class RequirementGroupAdmin(admin.ModelAdmin):
    list_display = (
        "course",
        "name",
        "group_type",
        "required_number",
    )

    inlines = [
        RequirementSubjectInline,
    ]