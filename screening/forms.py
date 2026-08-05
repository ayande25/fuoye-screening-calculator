from django import forms
from .models import Course

GRADE_CHOICES = [
    ("A1", "A1"),
    ("B2", "B2"),
    ("B3", "B3"),
    ("C4", "C4"),
    ("C5", "C5"),
    ("C6", "C6"),
    ("D7", "D7"),
    ("E8", "E8"),
    ("F9", "F9"),
]


class ScreeningForm(forms.Form):

    course = forms.ModelChoiceField(
        queryset=Course.objects.order_by("name"),
        empty_label="Select Course"
    )

    jamb_score = forms.IntegerField(
        min_value=0,
        max_value=400
    )

    sittings = forms.ChoiceField(
        choices=[
            (1, "One Sitting"),
            (2, "Two Sittings"),
        ]
    )

    SUBJECTS = [
        "English Language",
        "Mathematics",
        "Biology",
        "Chemistry",
        "Physics",
        "Agricultural Science",
        "Economics",
        "Government",
        "History",
        "Geography",
        "Commerce",
        "Financial Accounting",
        "Book Keeping",
        "Literature in English",
        "Christian Religious Knowledge",
        "Islamic Religious Knowledge",
        "French Language",
        "Yoruba Language",
        "Igbo Language",
        "Hausa Language",
        "Further Mathematics",
        "Technical Drawing",
        "Fine Art",
        "Home Economics",
        "Food and Nutrition",
        "Health Science",
        "Data Processing",
        "Computer Studies",
        "Information and Communication Technology",
        "Statistics",
        "Business Studies",
        "Marketing",
        "Office Practice",
        "Basic Science",
        "Basic Electricity",
        "Building Construction",
        "Elementary Surveying",
        "Animal Husbandry",
        "Social Studies",
        "Civic Education",
        "Music",
    ]

    SUBJECT_CHOICES = [("", "Select Subject")] + [
        (s, s) for s in SUBJECTS
    ]

    for i in range(1, 10):
        locals()[f"subject_{i}"] = forms.ChoiceField(
            choices=SUBJECT_CHOICES,
            required=False,
        )

        locals()[f"grade_{i}"] = forms.ChoiceField(
            choices=GRADE_CHOICES,
            required=False,
        )