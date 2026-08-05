from django.core.management.base import BaseCommand
from .utils import seed_course


class Command(BaseCommand):
    help = "Seed Faculty of Education O'Level requirements"

    def handle(self, *args, **options):
        faculty = "Faculty of Education"

        courses = [
            {
                "name": "Agricultural Education",
                "cutoff": 54.85,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Chemistry",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Physics",
                            "Economics",
                            "Geography",
                            "Biology",
                            "Agricultural Science",
                        ],
                    },
                ],
            },

            {
                "name": "Biology Education",
                "cutoff": 57.95,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                    "Chemistry",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Physics",
                            "Further Mathematics",
                            "Civic Education",
                            "Economics",
                            "Geography",
                            "Technical Drawing",
                        ],
                    },
                ],
            },

            {
                "name": "Chemistry Education",
                "cutoff": 50.30,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Chemistry",
                    "Physics",
                    "Biology",
                ],
            },

            {
                "name": "Mathematics Education",
                "cutoff": 52.80,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Chemistry",
                    "Biology",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Physics",
                            "Further Mathematics",
                            "Economics",
                            "Geography",
                        ],
                    },
                ],
            },

            {
                "name": "Physics Education",
                "cutoff": 53.50,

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
                            "Geography",
                            "Biology",
                        ],
                    },
                ],
            },

            {
                "name": "Educational Technology",
                "cutoff": 52.50,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Further Mathematics",
                            "Technical Drawing",
                            "Building and Engineering Drawing",
                            "Biology",
                            "Agricultural Science",
                            "Chemistry",
                        ],
                    },
                ],
            },
            {
                "name": "Business Education",
                "cutoff": 60.10,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "compulsory_groups": [
                    {
                        "name": "Economics or Commerce",
                        "required": 1,
                        "subjects": [
                            "Economics",
                            "Commerce",
                        ],
                    },
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "Government",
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
                    },
                ],
            },

            {
                "name": "Educational Management",
                "cutoff": 57.50,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "compulsory_groups": [
                    {
                        "name": "Economics or Commerce",
                        "required": 1,
                        "subjects": [
                            "Economics",
                            "Commerce",
                        ],
                    },
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "Government",
                            "History",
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
                            "Computer Studies",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Agricultural Science",
                            "Further Mathematics",
                        ],
                    },
                ],
            },

            {
                "name": "Economics Education",
                "cutoff": 55.65,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Economics",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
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
                        ],
                    },
                ],
            },

            {
                "name": "English Language Education",
                "cutoff": 59.20,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Literature in English",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "Government",
                            "History",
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
                            "Economics",
                            "Commerce",
                            "Computer Studies",
                        ],
                    },
                ],
            },

            {
                "name": "Library and Information Science",
                "cutoff": 61.10,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "Government",
                            "History",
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
                            "Commerce",
                            "Economics",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Agricultural Science",
                            "Further Mathematics",
                            "Computer Studies",
                            "Information and Communication Technology",
                            "Music",
                        ],
                    },
                ],
            },

            {
                "name": "Human Kinetics",
                "cutoff": 54.90,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Biology",
                            "Physics",
                            "Chemistry",
                            "Geography",
                            "General Education",
                            "Health Education",
                            "Health Science",
                            "Physical Education",
                            "Further Mathematics",
                            "Technical Drawing",
                            "Building and Engineering Drawing",
                            "Agricultural Science",
                            "Computer Studies",
                        ],
                    },
                ],
            },

            {
                "name": "Guidance and Counselling",
                "cutoff": 59.05,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "Government",
                            "History",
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
                            "Commerce",
                            "Economics",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Agricultural Science",
                            "Further Mathematics",
                            "Computer Studies",
                            "Information and Communication Technology",
                        ],
                    },
                ],
            },

            {
                "name": "Adult Education",
                "cutoff": 50.45,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Literature in English",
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
                            "Civic Education",
                        ],
                    },
                ],
            },

            {
                "name": "Health Education",
                "cutoff": 57.95,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Biology",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Chemistry",
                            "Physics",
                            "General Education",
                            "Health Education",
                            "Health Science",
                            "Physical Education",
                            "Further Mathematics",
                            "Technical Drawing",
                            "Building and Engineering Drawing",
                            "Agricultural Science",
                        ],
                    },
                ],
            },

            {
                "name": "Primary Education",
                "cutoff": 55.50,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                ],

                "alternative_groups": [
                    {
                        "required": 3,
                        "subjects": [
                            "Christian Religious Knowledge",
                            "Islamic Religious Knowledge",
                            "Igbo Language",
                            "Yoruba Language",
                            "Government",
                            "History",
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
                            "Commerce",
                            "Economics",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Agricultural Science",
                            "Further Mathematics",
                            "Computer Studies",
                            "Information and Communication Technology",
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
                "\nFaculty of Education seeded successfully!"
            )
        )
