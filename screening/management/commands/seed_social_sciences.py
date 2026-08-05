from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Social Sciences O'Level requirements"


    def handle(self, *args, **options):

        faculty = "Faculty of Social Sciences"


        courses = [

            {
                "name": "Criminology and Security Studies",
                "cutoff": 70.00,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Government",
                ],

                "alternatives": [
                    "History",
                    "Geography",
                    "Civic Education",
                    "Igbo Language",
                    "Economics",
                    "Christian Religious Knowledge",
                    "Islamic Religious Knowledge",
                    "Social Studies",
                    "Yoruba Language",
                    "Literature in English",
                    "Commerce",
                    "Biology",
                    "Physics",
                    "Chemistry",
                    "Animal Husbandry",
                    "Agricultural Science",
                    "Basic Science",
                    "Data Processing",
                    "Information and Communication Technology",
                    "Fishery",
                    "Statistics",
                ],
            },


            {
                "name": "Demography and Social Statistics",
                "cutoff": 52.00,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Economics",
                ],

                "alternatives": [
                    "Biology",
                    "Physics",
                    "Chemistry",
                    "Health Science",
                    "Home Economics",
                    "History",
                    "Government",
                    "Geography",
                    "Statistics",
                    "Civic Education",
                    "Agricultural Science",
                ],
            },


            {
                "name": "Economics and Development Studies",
                "cutoff": 64.55,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Economics",
                ],

                "alternatives": [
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
                    "Government",
                    "Civic Education",
                    "Geography",
                    "Statistics",
                    "History",
                    "Christian Religious Knowledge",
                    "Islamic Religious Knowledge",
                ],
            },


            {
                "name": "Peace and Conflict Studies",
                "cutoff": 62.45,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Government",
                ],

                "alternatives": [
                    "Animal Husbandry",
                    "History",
                    "Geography",
                    "Civic Education",
                    "Igbo Language",
                    "Christian Religious Knowledge",
                    "Islamic Religious Knowledge",
                    "Social Studies",
                    "Yoruba Language",
                    "Hausa Language",
                    "Literature in English",
                    "Biology",
                    "Agricultural Science",
                    "Basic Science",
                    "Data Processing",
                    "Information and Communication Technology",
                    "Economics",
                ],
            },


            {
                "name": "Political Science",
                "cutoff": 67.05,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Government",
                ],

                "alternatives": [
                    "History",
                    "Geography",
                    "Civic Education",
                    "Igbo Language",
                    "Christian Religious Knowledge",
                    "Islamic Religious Knowledge",
                    "Social Studies",
                    "Yoruba Language",
                    "Literature in English",
                    "Commerce",
                    "Biology",
                    "Agricultural Science",
                    "Basic Science",
                    "Data Processing",
                    "Information and Communication Technology",
                    "Economics",
                ],
            },


            {
                "name": "Psychology",
                "cutoff": 56.85,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                ],

                "alternatives": [
                    "Economics",
                    "Physics",
                    "Chemistry",
                    "Animal Husbandry",
                    "Agricultural Science",
                    "Basic Science",
                    "Data Processing",
                    "Basic Science and Technology",
                    "Health Science",
                    "Fishery",
                    "Government",
                    "Geography",
                    "Civic Education",
                ],
            },


            {
                "name": "Sociology",
                "cutoff": 63.95,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Government",
                ],

                "alternatives": [
                    "History",
                    "Geography",
                    "Civic Education",
                    "Igbo Language",
                    "Christian Religious Knowledge",
                    "Islamic Religious Knowledge",
                    "Social Studies",
                    "Yoruba Language",
                    "Literature in English",
                    "Hausa Language",
                    "Agricultural Science",
                    "Biology",
                    "Computer Studies",
                    "Economics",
                ],
            },

        ]


        for course in courses:

            seed_course(
                faculty_name=faculty,
                course_name=course["name"],
                cutoff=course["cutoff"],
                compulsory=course["compulsory"],
                alternatives=course["alternatives"],
            )


            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ {course['name']} seeded successfully."
                )
            )


        self.stdout.write(
            self.style.SUCCESS(
                "\nFaculty of Social Sciences seeded successfully!"
            )
        )