from django import forms
from django.contrib.auth import get_user_model
from courses.models import Course
from enrollments.models import Enrollment

User = get_user_model()

class EnrollStudentForm(forms.Form):
    email = forms.EmailField(label='E-mail do Aluno')
    course = forms.ModelChoiceField(queryset=Course.objects.none(), label='Curso')

    def __init__(self, *args, **kwargs):
        self.school = kwargs.pop('school', None)
        super().__init__(*args, **kwargs)
        if self.school:
            self.fields['course'].queryset = Course.objects.filter(school=self.school, is_active=True)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        # We can either require the user to exist or create it in the view.
        # For simplicity, we will just pass the email to the view.
        return email
