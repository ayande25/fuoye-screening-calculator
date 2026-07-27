from django.shortcuts import render
from django.http import JsonResponse

from .forms import ScreeningForm
from .constants import GRADE_POINTS, SITTING_POINTS
from .models import CourseRequirement


def home(request):
    result = None

    if request.method == "POST":
        form = ScreeningForm(request.POST)

        if form.is_valid():
            course = form.cleaned_data["course"]
            jamb_score = form.cleaned_data["jamb_score"]
            sittings = form.cleaned_data["sittings"]

            grades = [
                form.cleaned_data["english"],
                form.cleaned_data["mathematics"],
                form.cleaned_data["subject3"],
                form.cleaned_data["subject4"],
                form.cleaned_data["subject5"],
            ]

            # Calculate O'Level Points
            olevel_points = sum(
                GRADE_POINTS[grade]
                for grade in grades
            )

            # Calculate JAMB Points
            jamb_points = (jamb_score / 400) * 60

            # Sitting Points
            sitting_points = SITTING_POINTS[sittings]

            # Aggregate Score
            aggregate = (
                jamb_points
                + olevel_points
                + sitting_points
            )

            # Compare with course cutoff
            qualified = aggregate >= course.last_cutoff

            result = {
                "course": course.name,
                "faculty": course.faculty.name,
                "jamb_score": jamb_score,
                "jamb_points": round(jamb_points, 2),
                "olevel_points": olevel_points,
                "sitting_points": sitting_points,
                "aggregate": round(aggregate, 2),
                "cutoff": course.last_cutoff,
                "qualified": qualified,
            }

    else:
        form = ScreeningForm()

    return render(
        request,
        "screening/home.html",
        {
            "form": form,
            "result": result,
        },
    )


def course_subjects(request, course_id):

    requirements = (
        CourseRequirement.objects
        .filter(course_id=course_id)
        .prefetch_related("alternative_subjects")
        .order_by("order")
    )

    data = []

    for requirement in requirements:

        subject_name = requirement.subject.name

        alternatives = requirement.alternative_subjects.all()

        if alternatives.exists():
            alternative_names = [
                subject.name for subject in alternatives
            ]

            subject_name += " / " + " / ".join(alternative_names)

        data.append({
            "name": subject_name,
            "order": requirement.order,
        })

    return JsonResponse(data, safe=False)