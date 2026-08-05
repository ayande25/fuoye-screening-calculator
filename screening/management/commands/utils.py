from screening.models import (
    Faculty,
    Subject,
    Course,
    RequirementGroup,
    RequirementSubject,
)


def get_subject(name):
    subject, _ = Subject.objects.get_or_create(
        name=name
    )

    return subject


def seed_course(
        faculty_name,
        course_name,
        cutoff,
        compulsory=None,
        alternatives=None,
        alternative_groups=None,
        compulsory_groups=None,
):
    faculty, _ = Faculty.objects.get_or_create(
        name=faculty_name
    )

    course, _ = Course.objects.get_or_create(
        name=course_name,
        defaults={
            "faculty": faculty,
            "last_cutoff": cutoff,
        }
    )

    course.faculty = faculty
    course.last_cutoff = cutoff
    course.save()

    # Remove old requirements
    course.requirement_groups.all().delete()

    order = 1

    # ======================
    # OLD STYLE COMPULSORY
    # ======================

    if compulsory:

        for subject_name in compulsory:
            group = RequirementGroup.objects.create(
                course=course,
                name=subject_name,
                group_type="COMPULSORY",
                required_number=1,
                order=order,
            )

            RequirementSubject.objects.create(
                group=group,
                subject=get_subject(subject_name),
            )

            order += 1

    # ======================
    # NEW STYLE COMPULSORY GROUPS
    # ======================

    if compulsory_groups:

        for group_data in compulsory_groups:

            group = RequirementGroup.objects.create(
                course=course,
                name=group_data["name"],
                group_type="COMPULSORY",
                required_number=group_data["required"],
                order=order,
            )

            for subject_name in group_data["subjects"]:
                RequirementSubject.objects.create(
                    group=group,
                    subject=get_subject(subject_name),
                )

            order += 1

    # ======================
    # OLD STYLE ALTERNATIVES
    # ======================

    if alternative_groups is None and alternatives:
        alternative_groups = [
            {
                "name": "Alternative Subjects",
                "required": 2,
                "subjects": alternatives,
            }
        ]

    # ======================
    # NEW STYLE ALTERNATIVE GROUPS
    # ======================

    if alternative_groups:

        for group_data in alternative_groups:

            group = RequirementGroup.objects.create(
                course=course,
                name=group_data.get(
                    "name",
                    f"Choose {group_data['required']} alternative subjects"
                ),
                group_type="ALTERNATIVE",
                required_number=group_data["required"],
                order=order,
            )

            for subject_name in group_data["subjects"]:
                RequirementSubject.objects.create(
                    group=group,
                    subject=get_subject(subject_name),
                )

            order += 1

            return course