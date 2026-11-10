from django import forms
from .models import Resume, Skill, Experience, Education, Project, Achievement, Certification

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = [
            'name', 'job_role', 'email', 'phone', 'linkedin', 'github',
            'summary', 'template', 'color', 'profile_image', 'signature'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. John Doe', 'class': 'form-input'}),
            'job_role': forms.TextInput(attrs={'placeholder': 'e.g. Senior Software Engineer', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'e.g. john.doe@example.com', 'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'placeholder': 'e.g. +1 (555) 234-5678', 'class': 'form-input'}),
            'linkedin': forms.URLInput(attrs={'placeholder': 'https://linkedin.com/in/username', 'class': 'form-input'}),
            'github': forms.URLInput(attrs={'placeholder': 'https://github.com/username', 'class': 'form-input'}),
            'summary': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Write a compelling summary about your professional background, expertise, and career accomplishments...',
                'class': 'form-input'
            }),
            'template': forms.Select(attrs={'class': 'form-select', 'id': 'template-select'}),
            'color': forms.Select(attrs={'class': 'form-select', 'id': 'color-select'}),
            'profile_image': forms.FileInput(attrs={'class': 'form-file-input', 'accept': 'image/*'}),
            'signature': forms.FileInput(attrs={'class': 'form-file-input', 'accept': 'image/*'}),
        }


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Python, React, PostgreSQL, Docker', 'class': 'form-input'}),
        }


class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = ['company', 'role', 'duration', 'description']
        widgets = {
            'company': forms.TextInput(attrs={'placeholder': 'e.g. Google or TechCorp Inc.', 'class': 'form-input'}),
            'role': forms.TextInput(attrs={'placeholder': 'e.g. Lead Software Engineer', 'class': 'form-input'}),
            'duration': forms.TextInput(attrs={'placeholder': 'e.g. Jan 2022 - Present', 'class': 'form-input'}),
            'description': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': '• Describe key responsibilities and measurable achievements\n• Built scalable microservices improving performance by 40%',
                'class': 'form-input'
            }),
        }


class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = ['degree', 'college', 'year']
        widgets = {
            'degree': forms.TextInput(attrs={'placeholder': 'e.g. B.S. in Computer Science', 'class': 'form-input'}),
            'college': forms.TextInput(attrs={'placeholder': 'e.g. Stanford University', 'class': 'form-input'}),
            'year': forms.TextInput(attrs={'placeholder': 'e.g. 2018 - 2022', 'class': 'form-input'}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'tech', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. AI Resume Builder Web App', 'class': 'form-input'}),
            'tech': forms.TextInput(attrs={'placeholder': 'e.g. Django, Python, SQLite, HTML5/CSS3', 'class': 'form-input'}),
            'description': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Describe project objective, architecture, and key features...',
                'class': 'form-input'
            }),
        }


class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        fields = ['text']
        widgets = {
            'text': forms.TextInput(attrs={'placeholder': 'e.g. 1st Place at National Hackathon 2025 out of 400 teams', 'class': 'form-input'}),
        }


class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. AWS Certified Solutions Architect - Professional', 'class': 'form-input'}),
        }


SkillFormSet = forms.inlineformset_factory(Resume, Skill, form=SkillForm, extra=1, can_delete=True)
ExperienceFormSet = forms.inlineformset_factory(Resume, Experience, form=ExperienceForm, extra=1, can_delete=True)
EducationFormSet = forms.inlineformset_factory(Resume, Education, form=EducationForm, extra=1, can_delete=True)
ProjectFormSet = forms.inlineformset_factory(Resume, Project, form=ProjectForm, extra=1, can_delete=True)
AchievementFormSet = forms.inlineformset_factory(Resume, Achievement, form=AchievementForm, extra=1, can_delete=True)
CertificationFormSet = forms.inlineformset_factory(Resume, Certification, form=CertificationForm, extra=1, can_delete=True)
