from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Computer and Information Engineering O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Computer and Information Engineering"

        courses = [

            {
                "name": "Systems Engineering",
                "cutoff": 58.55,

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
                "name": "Information and Communication Engineering",
                "cutoff": 58.75,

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
                "\nFaculty of Computer and Information Engineering seeded successfully!"
            )
        )