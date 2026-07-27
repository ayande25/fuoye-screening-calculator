from django.core.management.base import BaseCommand
from screening.models import (
    Faculty,
    Subject,
    Course,
    CourseRequirement,
)


class Command(BaseCommand):
    help = "Seed Faculty of Arts courses and O'Level requirements"

    def handle(self, *args, **kwargs):

        arts_faculty, _ = Faculty.objects.get_or_create(
            name="Faculty of Arts"
        )

        arts_data = {
            "English And Literary Studies": {
                "cutoff": 66.35,
                "requirements": [
                    ("Mathematics", []),
                    ("English Language", []),
                    ("Literature in English", []),
                    ("Government", [
                        "Economics",
                        "History",
                        "Geography",
                        "Civic Education",
                        "Igbo Language",
                        "Christian Religious Knowledge",
                        "Islamic Religious Knowledge",
                        "Yoruba Language",
                        "French Language",
                    ]),
                ],
            },

            "History And International Studies": {
                "cutoff": 67.90,
                "requirements": [
                    ("Mathematics", []),
                    ("English Language", []),
                    ("Government", ["History"]),
                    ("Literature in English", [
                        "Christian Religious Knowledge",
                        "Islamic Religious Knowledge",
                        "Yoruba Language",
                        "Igbo Language",
                        "Geography",
                        "Economics",
                    ]),
                ],
            },

            "Linguistics and Languages": {
                "cutoff": 63.70,
                "requirements": [
                    ("Mathematics", []),
                    ("English Language", []),
                    ("Yoruba Language", [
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
                    ]),
                ],
            },

            "Theatre And Media Arts": {
                "cutoff": 64.40,
                "requirements": [
                    ("Mathematics", []),
                    ("English Language", []),
                    ("Literature in English", []),
                    ("Government", [
                        "Economics",
                        "History",
                        "Geography",
                        "Civic Education",
                        "Igbo Language",
                        "Christian Religious Knowledge",
                        "Islamic Religious Knowledge",
                        "Yoruba Language",
                        "French Language",
                    ]),
                ],
            },

            "Philosophy": {
                "cutoff": 60.35,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Literature in English", [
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
                    ]),
                ],
            },

            "Religious Studies": {
                "cutoff": 52.95,
                "requirements": [
                    ("English Language", []),
                    ("Mathematics", []),
                    ("Christian Religious Knowledge", [
                        "Islamic Religious Knowledge",
                        "Literature in English",
                        "History",
                        "French Language",
                        "Yoruba Language",
                        "Hausa Language",
                        "Geography",
                        "Economics",
                        "Government",
                        "Igbo Language",
                    ]),
                ],
            },
        }

        for course_name, data in arts_data.items():

            course, _ = Course.objects.get_or_create(
                name=course_name,
                defaults={
                    "faculty": arts_faculty,
                    "last_cutoff": data["cutoff"],
                },
            )

            course.faculty = arts_faculty
            course.last_cutoff = data["cutoff"]
            course.save()

            CourseRequirement.objects.filter(course=course).delete()

            for order, (main_subject, alternatives) in enumerate(
                data["requirements"],
                start=1,
            ):

                subject, _ = Subject.objects.get_or_create(
                    name=main_subject
                )

                requirement = CourseRequirement.objects.create(
                    course=course,
                    subject=subject,
                    order=order,
                )

                for alt in alternatives:
                    alt_subject, _ = Subject.objects.get_or_create(
                        name=alt
                    )
                    requirement.alternative_subjects.add(alt_subject)

            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ {course_name} seeded successfully."
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nFaculty of Arts seeded successfully!"
            )
        )