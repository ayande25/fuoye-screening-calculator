from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Arts O'Level requirements"


    def handle(self, *args, **options):

        faculty = "Faculty of Arts"


        courses = [

            {
                "name": "English And Literary Studies",
                "cutoff": 66.35,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Literature in English",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Government",
                            "Economics",
                            "History",
                            "Geography",
                            "Civic Education",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Social Studies",
                            "Yoruba Language",
                            "French Language",
                        ],
                    },
                ],
            },


            {
                "name": "History And International Studies",
                "cutoff": 67.90,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "compulsory_groups": [
                    {
                        "name": "Government or History",
                        "required": 1,
                        "subjects": [
                            "Government",
                            "History",
                        ],
                    },
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Civic Education",
                            "Christian Religious Knowledge",
                            "French Language",
                            "Geography",
                            "Islamic Religious Knowledge",
                            "Literature in English",
                            "Hausa Language",
                            "Yoruba Language",
                            "Igbo Language",
                        ],
                    },
                ],
            },


            {
                "name": "Linguistics and Languages",
                "cutoff": 63.70,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Yoruba Language",
                            "Government",
                            "Computer Studies",
                            "Agricultural Science",
                            "Biology",
                            "Economics",
                            "History",
                            "Geography",
                            "Civic Education",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Social Studies",
                            "French Language",
                            "Literature in English",
                        ],
                    },
                ],
            },
            {
                "name": "Theatre And Media Arts",
                "cutoff": 64.40,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Literature in English",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Government",
                            "Economics",
                            "History",
                            "Geography",
                            "Civic Education",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Social Studies",
                            "Yoruba Language",
                            "French Language",
                        ],
                    },
                ],
            },


            {
                "name": "Philosophy",
                "cutoff": 60.35,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Literature in English",
                            "History",
                            "French Language",
                            "Yoruba Language",
                            "Hausa Language",
                            "Geography",
                            "Physics",
                            "Economics",
                            "Government",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                        ],
                    },
                ],
            },


            {
                "name": "Religious Studies",
                "cutoff": 52.95,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Literature in English",
                            "History",
                            "French Language",
                            "Yoruba Language",
                            "Hausa Language",
                            "Geography",
                            "Physics",
                            "Economics",
                            "Government",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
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
                "\nFaculty of Arts seeded successfully!"
            )
        )