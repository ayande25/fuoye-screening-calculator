from django.core.management.base import BaseCommand
from screening.models import (
    Faculty,
    Subject,
    Course,
    CourseRequirement,
)


class Command(BaseCommand):
    help = "Seed Faculty of Basic Medical Sciences courses and O'Level requirements"

    def handle(self, *args, **kwargs):

        faculty, _ = Faculty.objects.get_or_create(
            name="Faculty of Basic Medical Sciences"
        )

        courses = {
            "Anatomy": 66.15,
            "Medical Laboratory Science": 75.70,
            "Nursing": 78.55,
            "Physiology": 65.80,
            "Radiography and Radiation Science": 74.05,
        }

        requirements = [
            "English Language",
            "Mathematics",
            "Biology",
            "Physics",
            "Chemistry",
        ]

        for course_name, cutoff in courses.items():

            course, _ = Course.objects.get_or_create(
                name=course_name,
                defaults={
                    "faculty": faculty,
                    "last_cutoff": cutoff,
                },
            )

            course.faculty = faculty
            course.last_cutoff = cutoff
            course.save()

            CourseRequirement.objects.filter(course=course).delete()

            for order, subject_name in enumerate(requirements, start=1):

                subject, _ = Subject.objects.get_or_create(
                    name=subject_name
                )

                CourseRequirement.objects.create(
                    course=course,
                    subject=subject,
                    order=order,
                )

            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ {course_name} seeded successfully."
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nFaculty of Basic Medical Sciences seeded successfully!"
            )
        )