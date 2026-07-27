from django.core.management.base import BaseCommand
from screening.models import Faculty, Subject, Course, CourseRequirement


ENGINEERING = [
    {
        "course": "Agricultural and Bio-resources Engineering",
        "cutoff": 58.90,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Biology",
                "Agricultural Science",
                "Further Mathematics",
                "Technical Drawing",
            ),
        ],
    },
    {
        "course": "Civil Engineering",
        "cutoff": 66.25,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Further Mathematics",
                "Technical Drawing",
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Computer Engineering",
        "cutoff": 65.90,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Further Mathematics",
                "Technical Drawing",
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Electrical and Electronics Engineering",
        "cutoff": 66.00,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Further Mathematics",
                "Technical Drawing",
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Mechanical Engineering",
        "cutoff": 66.40,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Further Mathematics",
                "Technical Drawing",
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Mechatronics Engineering",
        "cutoff": 69.85,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Further Mathematics",
                "Technical Drawing",
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
    {
        "course": "Materials and Metallurgical Engineering",
        "cutoff": 59.45,
        "subjects": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
            (
                "Further Mathematics",
                "Technical Drawing",
                "Biology",
                "Agricultural Science",
            ),
        ],
    },
]


class Command(BaseCommand):
    help = "Import FUOYE Engineering courses"

    def handle(self, *args, **kwargs):

        faculty, _ = Faculty.objects.get_or_create(
            name="Engineering"
        )

        for item in ENGINEERING:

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
                "Engineering courses imported successfully!"
            )
        )