from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Management Sciences O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Management Sciences"

        courses = [

            {
                "name": "Accounting",
                "cutoff": 71.25,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Economics",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Commerce",
                            "Office Practice",
                            "Statistics",
                            "Financial Accounting",
                            "Book Keeping",
                            "Secretariat Studies",
                            "Government",
                            "Marketing",
                            "Geography",
                            "Civic Education",
                        ],
                    },
                ],
            },


            {
                "name": "Finance",
                "cutoff": 64.05,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Economics",
                    "Government",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Financial Accounting",
                            "Book Keeping",
                            "Commerce",
                            "Statistics",
                            "Marketing",
                            "Accounting",
                            "Secretariat Studies",
                            "Geography",
                        ],
                    },
                ],
            },


            {
                "name": "Business Administration",
                "cutoff": 66.05,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Economics",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Commerce",
                            "Statistics",
                            "Financial Accounting",
                            "Book Keeping",
                            "Secretariat Studies",
                            "Government",
                            "Marketing",
                        ],
                    },
                ],
            },


            {
                "name": "Public Administration",
                "cutoff": 63.65,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Economics",
                    "Government",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Commerce",
                            "Statistics",
                            "Financial Accounting",
                            "Book Keeping",
                            "Secretariat Studies",
                            "Marketing",
                            "Geography",
                        ],
                    },
                ],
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
                "\nFaculty of Management Sciences seeded successfully!"
            )
        )