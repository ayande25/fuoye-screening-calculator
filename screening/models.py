from django.db import models


class Faculty(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )


    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Faculties"


    def __str__(self):
        return self.name




class Subject(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )


    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Subjects"


    def __str__(self):
        return self.name




class Course(models.Model):

    name = models.CharField(
        max_length=150,
        unique=True
    )


    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="courses"
    )


    last_cutoff = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )


    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Courses"


    def __str__(self):
        return self.name




class RequirementGroup(models.Model):

    GROUP_TYPES = (
        ("COMPULSORY", "Compulsory"),
        ("ALTERNATIVE", "Alternative"),
    )


    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="requirement_groups"
    )


    name = models.CharField(
        max_length=100
    )


    group_type = models.CharField(
        max_length=20,
        choices=GROUP_TYPES
    )


    required_number = models.PositiveIntegerField(
        default=1,
        help_text="Number of subjects required from this group"
    )

    order = models.PositiveIntegerField(
        default=1,
        help_text="Position of this requirement in the 5 O'Level subjects"
    )

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "Requirement Groups"


    def __str__(self):
        return f"{self.course.name} - {self.name}"





class RequirementSubject(models.Model):

    group = models.ForeignKey(
        RequirementGroup,
        on_delete=models.CASCADE,
        related_name="subjects"
    )


    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="requirement_subjects"
    )


    class Meta:
        unique_together = (
            "group",
            "subject",
        )
        ordering = ["subject__name"]
        verbose_name_plural = "Requirement Subjects"


    def __str__(self):
        return f"{self.group.course.name} - {self.subject.name}"