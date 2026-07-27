from django.db import models


class Faculty(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Faculties"

    def __str__(self):
        return self.name


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=150, unique=True)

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

    def __str__(self):
        return self.name


class CourseRequirement(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="requirements"
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="primary_requirements"
    )

    alternative_subjects = models.ManyToManyField(
        Subject,
        blank=True,
        related_name="alternative_requirements"
    )

    is_compulsory = models.BooleanField(default=True)

    group = models.PositiveSmallIntegerField(default=1)

    order = models.PositiveSmallIntegerField(default=1)

    class Meta:
        ordering = ["course", "order"]

    def __str__(self):
        return f"{self.course} - {self.subject}"