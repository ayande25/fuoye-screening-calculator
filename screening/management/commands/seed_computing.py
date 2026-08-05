from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Computing O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Computing"

        courses = [

            {
                "name": "Computer Science",
                "cutoff": 69.20,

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
                            "Agricultural Science",
                            "Biology",
                        ],
                    },
                ],
            },


            {
                "name": "Cyber Security",
                "cutoff": 62.25,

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
                            "Technical Drawing",
                            "Building and Engineering Drawing",
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Software Engineering",
                "cutoff": 62.00,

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
                            "Technical Drawing",
                            "Building and Engineering Drawing",
                            "Biology",
                            "Agricultural Science",
                            "Basic Electricity",
                        ],
                    },
                ],
            },


            {
                "name": "Data Science and Analytics",
                "cutoff": 60.50,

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
                            "Agricultural Science",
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
                    f"✓ {course['name']} seeded successfully."
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nFaculty of Computing seeded successfully!"
            )
        )