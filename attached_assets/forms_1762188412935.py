from django import forms
from .models import Applicant

class ApplicantForm(forms.ModelForm):
    class Meta:
        model = Applicant
        fields = ['full_name', 'email', 'phone', 'experience_years',
                  'preferred_role', 'location', 'expected_ctc', 'skills', 'resume_url']
