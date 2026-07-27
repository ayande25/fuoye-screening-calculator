from django.core.management.base import BaseCommand
from .utils import seed_course


class Command(BaseCommand):
    help = "Seed Faculty of Education (Arts programmes)"

    def handle(self, *args, **options):

        faculty = "Faculty of Education"

        common_minor = [
            "Christian Religious Knowledge",
            "Islamic Religious Knowledge",
            "Igbo Language",
            "Yoruba Language",
            "Government",
            "History",
            "French Language",
            "Geography",
            "Economics",
            "Civic Education",
        ]

        courses = [
            {
                "name": "Adult Education",
                "cutoff": 50.45,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Literature in English", common_minor),
                ],
            },
            {
                "name": "English Language Education",
                "cutoff": 59.20,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Literature in English",
                        [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Yoruba Language",
                            "Government",
                            "Geography",
                            "Economics",
                            "History",
                            "French Language",
                            "Civic Education",
                        ],
                    ),
                ],
            },
            {
                "name": "Guidance and Counselling",
                "cutoff": 59.05,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Government",
                        [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "History",
                            "Geography",
                            "Economics",
                            "Biology",
                            "Physics",
                            "Chemistry",
                            "Agricultural Science",
                            "Further Mathematics",
                            "Computer Studies",
                            "Information and Communication Technology",
                            "Civic Education",
                        ],
                    ),
                ],
            },
            {
                "name": "Library and Information Science",
                "cutoff": 61.10,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Government",
                        [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "History",
                            "Literature in English",
                            "Geography",
                            "Economics",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Agricultural Science",
                            "Further Mathematics",
                            "Computer Studies",
                            "Information and Communication Technology",
                            "Music",
                            "Civic Education",
                        ],
                    ),
                ],
            },
            {
                "name": "Primary Education",
                "cutoff": 55.50,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Government",
                        [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "History",
                            "Literature in English",
                            "Geography",
                            "Economics",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Agricultural Science",
                            "Further Mathematics",
                            "Computer Studies",
                            "Information and Communication Technology",
                            "Civic Education",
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
                "\nFaculty of Education (Arts) seeded successfully!"
            )
        )