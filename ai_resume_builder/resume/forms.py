from django import forms
from .models import Resume, Skill, Experience, Education, Project, Achievement, Certification

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['name', 'job_role', 'email', 'phone', 'linkedin', 'github',
                  'summary', 'template', 'color', 'profile_image', 'signature']
        widgets = {
            'summary': forms.Textarea(attrs={'rows': 3}),
            'color': forms.Select(attrs={'class': 'color-picker'}),
        }

SkillFormSet = forms.inlineformset_factory(Resume, Skill, fields=['name'], extra=1, can_delete=True)
ExperienceFormSet = forms.inlineformset_factory(Resume, Experience, fields=['company', 'role', 'duration', 'description'], extra=1, can_delete=True)
EducationFormSet = forms.inlineformset_factory(Resume, Education, fields=['degree', 'college', 'year'], extra=1, can_delete=True)
ProjectFormSet = forms.inlineformset_factory(Resume, Project, fields=['name', 'description', 'tech'], extra=1, can_delete=True)
AchievementFormSet = forms.inlineformset_factory(Resume, Achievement, fields=['text'], extra=1, can_delete=True)
CertificationFormSet = forms.inlineformset_factory(Resume, Certification, fields=['name'], extra=1, can_delete=True)