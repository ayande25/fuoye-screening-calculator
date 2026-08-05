from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Basic Medical Sciences O'Level requirements"


    def handle(self, *args, **options):

        faculty = "Faculty of Basic Medical Sciences"


        courses = [

            {
                "name": "Anatomy",
                "cutoff": 66.15,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
                ],
            },


            {
                "name": "Medical Laboratory Science",
                "cutoff": 75.70,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
                ],
            },


            {
                "name": "Nursing",
                "cutoff": 78.55,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
                ],
            },


            {
                "name": "Physiology",
                "cutoff": 65.80,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
                ],
            },


            {
                "name": "Radiography and Radiation Science",
                "cutoff": 74.05,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
                ],
            },

        ]


        for course in courses:

            seed_course(
                faculty_name=faculty,
                course_name=course["name"],
                cutoff=course["cutoff"],
                compulsory=course["compulsory"],
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ {course['name']} seeded successfully."
                )
            )


        self.stdout.write(
            self.style.SUCCESS(
                "\nFaculty of Basic Medical Sciences seeded successfully!"
            )
        )