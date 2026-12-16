
from django import forms
from django.forms import inlineformset_factory

from .models import Problem, TestCase


class ProblemForm(forms.ModelForm):

    class Meta:
        model = Problem
        fields = [
            "title",
            "description",
            "input_format",
            "output_format",
            "constraints",
            "difficulty",
            "time_limit",
            "memory_limit",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter problem title"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5
            }),
            "input_format": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3
            }),
            "output_format": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3
            }),
            "constraints": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3
            }),
        }


class TestCaseForm(forms.ModelForm):

    class Meta:
        model = TestCase
        fields = [
            "input_data",
            "expected_output",
            "is_sample",
            "points",
        ]

        widgets = {
            "input_data": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3
            }),
            "expected_output": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3
            }),
        }


TestCaseFormSet = inlineformset_factory(
    Problem,
    TestCase,
    form=TestCaseForm,
    extra=2,
    can_delete=True
)
