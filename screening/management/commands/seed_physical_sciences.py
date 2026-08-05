from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Physical Sciences O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Physical Sciences"

        courses = [

            {
                "name": "Chemistry",
                "cutoff": 56.55,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
                ],
            },


            {
                "name": "Industrial Chemistry",
                "cutoff": 57.45,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                    "Chemistry",
                    "Biology",
                ],
            },


            {
                "name": "Geology",
                "cutoff": 56.30,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Chemistry",
                    "Physics",
                ],
            },


            {
                "name": "Geophysics",
                "cutoff": 55.80,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                    "Chemistry",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Geography",
                            "Computer Studies",
                            "Biology",
                        ],
                    },
                ],
            },


            {
                "name": "Mathematics",
                "cutoff": 56.85,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                    "Chemistry",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Further Mathematics",
                            "Biology",
                        ],
                    },
                ],
            },


            {
                "name": "Statistics",
                "cutoff": 54.80,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Physics",
                            "Chemistry",
                            "Statistics",
                            "Further Mathematics",
                            "Economics",
                            "Geography",
                        ],
                    },
                ],
            },


            {
                "name": "Physics",
                "cutoff": 54.40,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Chemistry",
                    "Physics",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Further Mathematics",
                            "Geography",
                            "Biology",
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
                "Faculty of Physical Sciences seeded successfully."
            )
        )