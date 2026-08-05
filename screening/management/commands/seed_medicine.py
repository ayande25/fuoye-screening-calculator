from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Medicine O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Medicine"

        courses = [

            {
                "name": "Medicine and Surgery",
                "cutoff": 84.65,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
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
                self.style.SUCCESS(
                    f"✓ {course['name']} seeded successfully."
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nFaculty of Medicine seeded successfully!"
            )
        )