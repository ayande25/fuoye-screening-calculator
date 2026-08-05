from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):
    help = "Seed Faculty of Pharmacy O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Pharmacy"

        courses = [

            {
                "name": "Doctor of Pharmacy",
                "cutoff": 78.00,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Chemistry",
                    "Physics",
                    "Biology",
                ],

                "alternative_groups": [],
            },

        ]

        for course in courses:

            seed_course(
                faculty_name=faculty,
                course_name=course["name"],
                cutoff=course["cutoff"],
                compulsory=course.get("compulsory"),
                compulsory_groups=course.get("compulsory_groups"),
                alternatives=course.get("alternatives"),
                alternative_groups=course.get("alternative_groups"),
            )

        self.stdout.write(
            self.style.SUCCESS("Faculty of Pharmacy seeded successfully.")
        )