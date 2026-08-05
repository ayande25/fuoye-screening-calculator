from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Communication and Media Studies O'Level requirements"


    def handle(self, *args, **options):

        faculty = "Faculty of Communication and Media Studies"


        courses = [

            {
                "name": "Mass Communication",
                "cutoff": 68.50,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Literature in English",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "History",
                            "Government",
                            "Geography",
                            "Civic Education",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Social Studies",
                            "Yoruba Language",
                            "Biology",
                            "Physics",
                            "Chemistry",
                            "Animal Husbandry",
                            "Agricultural Science",
                            "Basic Science",
                            "Data Processing",
                            "Basic Electricity",
                            "Applied Electricity",
                            "Home Economics",
                            "Health Science",
                            "Home Management",
                            "Information and Communication Technology",
                            "Statistics",
                            "Economics",
                            "Commerce",
                        ],
                    },
                ],
            },


            {
                "name": "Broadcasting",
                "cutoff": 61.45,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "History",
                            "Government",
                            "Geography",
                            "Civic Education",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Social Studies",
                            "Yoruba Language",
                            "Biology",
                            "Physics",
                            "Chemistry",
                            "Animal Husbandry",
                            "Agricultural Science",
                            "Basic Science",
                            "Data Processing",
                            "Basic Electricity",
                            "Applied Electricity",
                            "Home Economics",
                            "Health Science",
                            "Home Management",
                            "Information and Communication Technology",
                            "Statistics",
                            "Economics",
                            "Commerce",
                            "Literature in English",
                        ],
                    },
                ],
            },


            {
                "name": "Journalism",
                "cutoff": 63.70,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Literature in English",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Government",
                            "History",
                            "Economics",
                            "Commerce",
                            "Civic Education",
                            "Geography",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Yoruba Language",
                            "Igbo Language",
                            "Biology",
                            "Physics",
                            "Chemistry",
                        ],
                    },
                ],
            },


            {
                "name": "Public Relations",
                "cutoff": 61.90,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "History",
                            "Government",
                            "Geography",
                            "Civic Education",
                            "Igbo Language",
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Social Studies",
                            "Yoruba Language",
                            "Biology",
                            "Physics",
                            "Chemistry",
                            "Animal Husbandry",
                            "Agricultural Science",
                            "Basic Science",
                            "Data Processing",
                            "Basic Electricity",
                            "Applied Electricity",
                            "Home Economics",
                            "Health Science",
                            "Home Management",
                            "Information and Communication Technology",
                            "Statistics",
                            "Economics",
                            "Commerce",
                            "Literature in English",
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
                "\nFaculty of Communication and Media Studies seeded successfully!"
            )
        )