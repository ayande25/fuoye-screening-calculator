from django import forms
from .models import Course

GRADE_CHOICES = [
    ("A1", "A1"),
    ("B2", "B2"),
    ("B3", "B3"),
    ("C4", "C4"),
    ("C5", "C5"),
    ("C6", "C6"),
]

SITTING_CHOICES = [
    ("1", "One Sitting"),
    ("2", "Two Sittings"),
]


class ScreeningForm(forms.Form):
    course = forms.ModelChoiceField(
        queryset=Course.objects.all(),
        empty_label="Select Course",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    jamb_score = forms.IntegerField(
        min_value=0,
        max_value=400,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your JAMB score"
        })
    )

    sittings = forms.ChoiceField(
        choices=SITTING_CHOICES,
        widget=forms.RadioSelect(attrs={
            "class": "form-check-input"
        })
    )

    english = forms.ChoiceField(
        choices=GRADE_CHOICES,
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    mathematics = forms.ChoiceField(
        choices=GRADE_CHOICES,
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    subject3 = forms.ChoiceField(
        choices=GRADE_CHOICES,
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    subject4 = forms.ChoiceField(
        choices=GRADE_CHOICES,
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    subject5 = forms.ChoiceField(
        choices=GRADE_CHOICES,
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )