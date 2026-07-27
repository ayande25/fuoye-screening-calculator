from django.core.management.base import BaseCommand
from screening.models import Faculty, Subject, Course, CourseRequirement


AGRICULTURE = [
    {
        "course": "Agricultural Economics and Extension",
        "cutoff": 57.60,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Animal Production and Health",
        "cutoff": 58.10,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Crop Science and Horticulture",
        "cutoff": 57.30,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Fisheries and Aquaculture",
        "cutoff": 57.30,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Food Science and Technology",
        "cutoff": 60.95,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Hospitality and Tourism Management",
        "cutoff": 58.45,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Soil Science and Land Resources Management",
        "cutoff": 52.40,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Water Resources Management and Agrometeorology",
        "cutoff": 52.90,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
]


class Command(BaseCommand):
    help = "Import FUOYE Agriculture courses"

    def handle(self, *args, **kwargs):

        faculty, _ = Faculty.objects.get_or_create(
            name="Agriculture"
        )

        for item in AGRICULTURE:

            course, _ = Course.objects.get_or_create(
                name=item["course"],
                defaults={
                    "faculty": faculty,
                    "last_cutoff": item["cutoff"],
                },
            )

            # Update existing course
            course.faculty = faculty
            course.last_cutoff = item["cutoff"]
            course.save()

            # Remove existing requirements
            CourseRequirement.objects.filter(
                course=course
            ).delete()

            # Create new requirements
            for order, subject_data in enumerate(
                item["subjects"], start=1
            ):

                if isinstance(subject_data, tuple):

                    primary = Subject.objects.get(
                        name=subject_data[0]
                    )

                    requirement = CourseRequirement.objects.create(
                        course=course,
                        subject=primary,
                        order=order,
                    )

                    for alt_name in subject_data[1:]:

                        alternative = Subject.objects.get(
                            name=alt_name
                        )

                        requirement.alternative_subjects.add(
                            alternative
                        )

                else:

                    subject = Subject.objects.get(
                        name=subject_data
                    )

                    CourseRequirement.objects.create(
                        course=course,
                        subject=subject,
                        order=order,
                    )

        self.stdout.write(
            self.style.SUCCESS(
                "Agriculture courses imported successfully!"
            )
        )