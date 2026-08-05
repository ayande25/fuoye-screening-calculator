from django.core.management.base import BaseCommand

from .utils import seed_course


class Command(BaseCommand):

    help = "Seed Faculty of Environmental Design and Management O'Level requirements"

    def handle(self, *args, **options):

        faculty = "Faculty of Environmental Design and Management"

        courses = [

            {
                "name": "Architecture",
                "cutoff": 64.70,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Geography",
                            "Technical Drawing",
                            "Fine Art",
                            "Chemistry",
                        ],
                    },
                ],
            },


            {
                "name": "Building",
                "cutoff": 60.10,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                    "Chemistry",
                ],

                "alternative_groups": [
                    {
                        "required": 1,
                        "subjects": [
                            "Technical Drawing",
                            "Economics",
                            "Geography",
                            "Building Construction",
                            "Biology",
                        ],
                    },
                ],
            },


            {
                "name": "Estate Management",
                "cutoff": 59.80,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Chemistry",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Geography",
                            "Building Construction",
                            "Surveying",
                            "Physics",
                            "Biology",
                            "Health Science",
                            "Technical Drawing",
                            "Agricultural Science",
                            "Fine Art",
                            "Information and Communication Technology",
                            "Electrical Installation and Maintenance Works",
                            "Plumbing and Pipe Fitting",
                            "Bricklaying and Concrete Work",
                        ],
                    },
                ],
            },


            {
                "name": "Quantity Surveying",
                "cutoff": 59.45,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Geography",
                            "Elementary Surveying",
                            "Technical Drawing",
                            "Chemistry",
                            "Economics",
                            "Biology",
                        ],
                    },
                ],
            },


            {
                "name": "Surveying and Geoinformatics",
                "cutoff": 60.20,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Physics",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Geography",
                            "Elementary Surveying",
                            "Technical Drawing",
                            "Chemistry",
                            "Economics",
                            "Biology",
                        ],
                    },
                ],
            },


            {
                "name": "Urban and Regional Planning",
                "cutoff": 54.25,

                "compulsory": [
                    "English Language",
                    "Mathematics",
                    "Geography",
                ],

                "alternative_groups": [
                    {
                        "required": 2,
                        "subjects": [
                            "Economics",
                            "Physics",
                            "Chemistry",
                            "Biology",
                            "Accounting",
                            "Art",
                            "History",
                            "Technical Drawing",
                            "Social Studies",
                            "Fine Art",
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
                "\nFaculty of Environmental Design and Management seeded successfully!"
            )
        )