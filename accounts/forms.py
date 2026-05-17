from django import forms
from django.contrib.auth import get_user_model
from schools.models import School, SchoolAdminProfile
from django.utils.text import slugify

User = get_user_model()

class SchoolRegistrationForm(forms.Form):
    school_name = forms.CharField(max_length=255, label="Nome da Escola")
    first_name = forms.CharField(max_length=100, label="Seu Nome")
    last_name = forms.CharField(max_length=100, label="Seu Sobrenome")
    email = forms.EmailField(label="E-mail Administrativo")
    password = forms.CharField(widget=forms.PasswordInput, label="Senha")
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este e-mail já está em uso.")
        return email

    def save(self):
        data = self.cleaned_data
        # 1. Create School
        school = School.objects.create(
            name=data['school_name'],
            slug=slugify(data['school_name'])
        )
        
        # 2. Create Admin User
        user = User.objects.create_user(
            email=data['email'],
            password=data['password'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            role='school_admin'
        )
        
        # 3. Create Profile
        SchoolAdminProfile.objects.create(
            user=user,
            school=school
        )
        
        return user
