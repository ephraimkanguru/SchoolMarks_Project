from django import forms
from .models import Mark, Student, SUBJECTS, GRADE_CHOICES

class MarkForm(forms.ModelForm):
    class Meta:
        model = Mark
        fields = ["student", "subject", "marks_obtained"]

class StudentFilterForm(forms.Form):
    grade = forms.ChoiceField(choices=GRADE_CHOICES)
