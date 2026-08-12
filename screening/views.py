from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.http import HttpResponse
from django.contrib.sitemaps import Sitemap
from .models import Course
from .constants import SITTING_POINTS
from .utils import calculate_screening_point



def course_checker(request, selected_course=None):

    courses = Course.objects.all()

    context = {
        "courses": courses
    }


    if request.method == "POST":


        course_id = request.POST.get("course")


        jamb_score = int(
            request.POST.get("jamb_score")
        )


        sitting = request.POST.get("sitting")



        course = get_object_or_404(
            Course,
            id=course_id
        )



        grades = []



        for key, value in request.POST.items():

            if (
                key.startswith("grade_")
                or
                key.startswith("alternative_grade_")
            ):

                if value:

                    grades.append(value)




        sitting_point = SITTING_POINTS.get(
            sitting,
            0
        )



        result = calculate_screening_point(

            jamb_score,

            grades,

            sitting_point

        )



        cutoff = float(
            course.last_cutoff
        )



        total = result["total"]



        difference = round(
            total - cutoff,
            2
        )



        if difference >= 5:

            status = "Strong Admission Chance"


        elif difference >= 0:

            status = "Competitive"


        elif difference >= -5:

            status = "Close to Cutoff"


        else:

            status = "Below Cutoff"




        context.update({

            "courses": courses,

            "result": result,

            "selected_course": course,

            "cutoff": cutoff,

            "difference": difference,

            "status": status,

            "jamb_score": request.POST.get(
                "jamb_score",
                ""
            ),

            "selected_sitting": request.POST.get(
                "sitting",
                ""
            ),

            "selected_course_id": request.POST.get(
                "course",
                ""
            ),

            "submitted_grades": request.POST,

        })



    return render(

        request,

        "screening/checker.html",

        context

    )







def course_requirements(request, course_id):


    course = get_object_or_404(

        Course,

        id=course_id

    )



    subjects = []



    groups = course.requirement_groups.prefetch_related(

        "subjects__subject"

    ).order_by("order")




    for group in groups:



        data = {

            "position": group.order,

            "type": group.group_type,

            "name": group.name,

            "required_number": group.required_number,

        }




        if group.group_type == "COMPULSORY":



            item = group.subjects.first()



            if item:


                data["subject"] = {

                    "id": item.subject.id,

                    "name": item.subject.name

                }



            else:


                data["subject"] = None






        else:



            options = []



            for item in group.subjects.all():



                options.append({

                    "id": item.subject.id,

                    "name": item.subject.name

                })




            data["options"] = options





        subjects.append(data)






    return JsonResponse({

        "course": course.name,

        "subjects": subjects

    })

from django.http import HttpResponse


def robots_txt(request):
    content = """User-agent: *
Allow: /
Sitemap: https://fuoye-screening-calculator.onrender.com/sitemap.xml
"""
    return HttpResponse(content, content_type="text/plain")