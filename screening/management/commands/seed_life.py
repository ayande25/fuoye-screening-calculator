from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Life Sciences O'Level requirements"


    def handle(self, *args, **options):

        faculty = "Life Sciences"


        courses = [

            {
                "name": "Animal and Environmental Biology",
                "cutoff": 57.70,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                    "Chemistry",
                    "Biology",
                ],
            },


            {
                "name": "Biochemistry",
                "cutoff": 64.40,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Chemistry",
                    "Physics",
                ],
            },


            {
                "name": "Environmental Management and Toxicology",
                "cutoff": 60.75,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Physics",
                    "Chemistry",
                ],
            },


            {
                "name": "Microbiology",
                "cutoff": 63.95,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Chemistry",
                    "Physics",
                ],

                "alternative_groups": [
                    {
                        "name": "Alternative Subjects",

                        "required": 1,

                        "subjects": [
                            "Agricultural Science",
                            "Health Science",
                        ],
                    },
                ],
            },


            {
                "name": "Plant Science and Biotechnology",
                "cutoff": 58.85,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                    "Chemistry",
                    "Biology",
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
                "\nFaculty of Life Sciences seeded successfully!"
            )
        )