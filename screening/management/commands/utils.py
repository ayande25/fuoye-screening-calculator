from screening.models import (
    Faculty,
    Subject,
    Course,
    CourseRequirement,
)


def get_subject(name):
    """
    Return a Subject instance, creating it if necessary.
    """
    subject, _ = Subject.objects.get_or_create(name=name)
    return subject


def seed_course(faculty_name, course_name, cutoff, requirements):
    """
    Seed a single course and its O'Level requirements.

    requirements = [
        ("English Language", []),
        ("Mathematics", []),
        ("Physics", ["Further Mathematics"]),
    ]
    """

    faculty, _ = Faculty.objects.get_or_create(
        name=faculty_name
    )

    course, _ = Course.objects.get_or_create(
        name=course_name,
        defaults={
            "faculty": faculty,
            "last_cutoff": cutoff,
        },
    )

    # Update existing course
    course.faculty = faculty
    course.last_cutoff = cutoff
    course.save(update_fields=["faculty", "last_cutoff"])

    # Remove old requirements
    CourseRequirement.objects.filter(course=course).delete()

    for order, (subject_name, alternatives) in enumerate(
        requirements,
        start=1,
    ):

        requirement = CourseRequirement.objects.create(
            course=course,
            subject=get_subject(subject_name),
            order=order,
        )

        if alternatives:
            requirement.alternative_subjects.set(
                [get_subject(name) for name in alternatives]
            )

    return course