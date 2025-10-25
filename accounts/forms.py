from django import forms
from django.contrib.auth.models import User
from .models import JobSeekerProfile

class JobSeekerRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username','email','password','first_name','last_name']

class JobSeekerProfileForm(forms.ModelForm):
    class Meta:
        model = JobSeekerProfile
        fields = ['phone','skills','resume','profile_pic']
