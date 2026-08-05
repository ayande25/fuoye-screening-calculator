from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Agriculture O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Agriculture"

        courses = [

            {
                "name": "Agricultural Economics and Extension",
                "cutoff": 57.60,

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
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Animal Production and Health",
                "cutoff": 58.10,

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
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Crop Science and Horticulture",
                "cutoff": 57.30,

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
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Fisheries and Aquaculture",
                "cutoff": 57.30,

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
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Food Science and Technology",
                "cutoff": 60.95,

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
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Hospitality and Tourism Management",
                "cutoff": 58.45,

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
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Soil Science and Land Resources Management",
                "cutoff": 52.40,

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
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },


            {
                "name": "Water Resources Management and Agrometeorology",
                "cutoff": 52.90,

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
                            "Biology",
                            "Agricultural Science",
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
                "\nFaculty of Agriculture seeded successfully!"
            )
        )