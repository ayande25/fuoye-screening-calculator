from django.core.management.base import BaseCommand
from .utils import seed_course


class Command(BaseCommand):
    help = "Seed Faculty of Education (Business Education programmes)"

    def handle(self, *args, **options):

        faculty = "Faculty of Education"

        courses = [
            {
                "name": "Business Education",
                "cutoff": 60.10,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Economics",
                        [
                            "Commerce",
                        ],
                    ),
                    (
                        "Government",
                        [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "History",
                            "Home Management",
                            "Arabic Studies",
                            "Data Processing",
                            "French Language",
                            "Civic Education",
                            "Cultural and Creative Arts",
                            "Financial Accounting",
                            "Office Practice",
                            "Marketing",
                            "Book Keeping",
                            "Geography",
                            "Business Studies",
                            "Insurance",
                            "Salesmanship",
                            "Information and Communication Technology",
                        ],
                    ),
                ],
            },
            {
                "name": "Economics Education",
                "cutoff": 55.65,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Economics", []),
                    (
                        "Government",
                        [
                            "Geography",
                            "Biology",
                            "Animal Husbandry",
                            "Agricultural Science",
                            "Basic Science",
                            "Data Processing",
                            "Information and Communication Technology",
                            "Basic Electricity",
                            "Home Economics",
                            "Home Management",
                            "Financial Accounting",
                            "Business Management",
                            "Civic Education",
                            "Statistics",
                            "History",
                            "Christian Religious Knowledge",
                        ],
                    ),
                ],
            },
            {
                "name": "Educational Management",
                "cutoff": 57.50,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    (
                        "Economics",
                        [
                            "Commerce",
                        ],
                    ),
                    (
                        "Government",
                        [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "History",
                            "Home Management",
                            "Arabic Studies",
                            "French Language",
                            "Data Processing",
                            "Civic Education",
                            "Financial Accounting",
                            "Office Practice",
                            "Marketing",
                            "Book Keeping",
                            "Geography",
                            "Business Studies",
                            "Insurance",
                            "Salesmanship",
                            "Computer Studies",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Agricultural Science",
                            "Further Mathematics",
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
                "\nFaculty of Education (Business) seeded successfully!"
            )
        )