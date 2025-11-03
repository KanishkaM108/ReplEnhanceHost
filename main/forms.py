from django import forms
from .models import Applicant

class ApplicantForm(forms.ModelForm):
    class Meta:
        model = Applicant
        fields = ['full_name', 'email', 'phone', 'experience_years',
                  'preferred_role', 'location', 'expected_ctc', 'skills', 'resume_url']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Years of Experience'}),
            'preferred_role': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Preferred Role (e.g., Software Engineer)'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Preferred Location'}),
            'expected_ctc': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Expected CTC (e.g., 10 LPA)'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Key Skills (comma separated)', 'rows': 3}),
            'resume_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'Resume URL (Google Drive, Dropbox, etc.)'}),
        }
