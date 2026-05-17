from django import forms
from django.core.exceptions import ValidationError
from .models import CourseMaterial
import os

class CourseMaterialForm(forms.ModelForm):
    class Meta:
        model = CourseMaterial
        fields = ['title', 'file']

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if file:
            # Check extension
            ext = os.path.splitext(file.name)[1].lower()
            valid_extensions = ['.pdf', '.md']
            if ext not in valid_extensions:
                raise ValidationError(f'Unsupported file extension {ext}. Only {", ".join(valid_extensions)} are allowed.')

            # Check size (max 10MB)
            max_size_kb = 10240 # 10MB
            if file.size > max_size_kb * 1024:
                raise ValidationError(f'File size exceeds the 10MB limit.')

        return file
