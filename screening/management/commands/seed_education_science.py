from django.core.management.base import BaseCommand
from .utils import seed_course


class Command(BaseCommand):
    help = "Seed Faculty of Education (Science Education programmes)"

    def handle(self, *args, **options):

        faculty = "Faculty of Education"

        courses = [
            {
                "name": "Agricultural Education",
                "cutoff": 54.85,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Chemistry", []),
                    ("Physics", [
                        "Economics",
                        "Geography",
                        "Biology",
                        "Agricultural Science",
                    ]),
                ],
            },
            {
                "name": "Biology Education",
                "cutoff": 57.95,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Biology", []),
                    ("Chemistry", [
                        "Physics",
                        "Further Mathematics",
                        "Civic Education",
                        "Economics",
                        "Geography",
                        "Technical Drawing",
                    ]),
                ],
            },
            {
                "name": "Chemistry Education",
                "cutoff": 50.30,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Chemistry", []),
                    ("Physics", []),
                    ("Biology", []),
                ],
            },
            {
                "name": "Mathematics Education",
                "cutoff": 52.80,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Chemistry", []),
                    ("Biology", [
                        "Physics",
                        "Further Mathematics",
                        "Economics",
                        "Geography",
                    ]),
                ],
            },
            {
                "name": "Physics Education",
                "cutoff": 53.50,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Chemistry", []),
                    ("Physics", [
                        "Further Mathematics",
                        "Geography",
                        "Biology",
                    ]),
                ],
            },
            {
                "name": "Health Education",
                "cutoff": 57.95,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Biology", [
                        "Chemistry",
                        "Physics",
                        "Health Education",
                        "Health Science",
                        "Physical Education",
                        "Further Mathematics",
                        "Technical Drawing",
                        "Building and Engineering Drawing",
                        "Agricultural Science",
                    ]),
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
                "\nFaculty of Education (Science) seeded successfully!"
            )
        )