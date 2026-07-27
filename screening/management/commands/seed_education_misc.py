from django.core.management.base import BaseCommand
from .utils import seed_course


class Command(BaseCommand):
    help = "Seed Faculty of Education (Miscellaneous programmes)"

    def handle(self, *args, **options):

        faculty = "Faculty of Education"

        courses = [
            {
                "name": "Educational Technology",
                "cutoff": 52.50,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Physics",
                        [
                            "Further Mathematics",
                            "Technical Drawing",
                            "Building and Engineering Drawing",
                            "Biology",
                            "Agricultural Science",
                            "Chemistry",
                        ],
                    ),
                ],
            },
            {
                "name": "Human Kinetics",
                "cutoff": 54.90,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Biology",
                        [
                            "Physics",
                            "Chemistry",
                            "Geography",
                            "Health Education",
                            "Health Science",
                            "Physical Education",
                            "Further Mathematics",
                            "Technical Drawing",
                            "Building and Engineering Drawing",
                            "Agricultural Science",
                            "Computer Studies",
                        ],
                    ),
                ],
            },
        ]

        for course in courses:
            seed_course(
                faculty_name=faculty,
                course_name=course["name"],
                cutoff=course["cutoff"],
                requirements=course["requirements"],
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ {course['name']} seeded successfully."
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nFaculty of Education seeded successfully!"
            )
        )