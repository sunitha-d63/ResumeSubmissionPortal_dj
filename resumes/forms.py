from django import forms
from .models import Resume

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['name', 'email', 'position', 'resume']

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')

        if not resume.name.endswith('.pdf'):
            raise forms.ValidationError("Only .pdf files are allowed.")

        if resume.size > 2 * 1024 * 1024:
            raise forms.ValidationError("File size must be under 2MB.")

        return resume
