from django.contrib import admin
from .models import Resume, Skill, Experience, Education, Project, Achievement, Certification

class SkillInline(admin.TabularInline): model = Skill
class ExperienceInline(admin.TabularInline): model = Experience
class EducationInline(admin.TabularInline): model = Education
class ProjectInline(admin.TabularInline): model = Project
class AchievementInline(admin.TabularInline): model = Achievement
class CertificationInline(admin.TabularInline): model = Certification

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    inlines = [SkillInline, ExperienceInline, EducationInline, ProjectInline, AchievementInline, CertificationInline]
    list_display = ['name', 'job_role', 'template', 'color']