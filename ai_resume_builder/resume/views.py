from django.shortcuts import render, redirect, get_object_or_404
from django.template.loader import get_template
from django.http import HttpResponse
from django.db import transaction
from xhtml2pdf import pisa
from .models import Resume
from .forms import ResumeForm, SkillFormSet, ExperienceFormSet, EducationFormSet, ProjectFormSet, AchievementFormSet, CertificationFormSet

def create_resume(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        skill_formset = SkillFormSet(request.POST)
        exp_formset = ExperienceFormSet(request.POST)
        edu_formset = EducationFormSet(request.POST)
        proj_formset = ProjectFormSet(request.POST)
        ach_formset = AchievementFormSet(request.POST)
        cert_formset = CertificationFormSet(request.POST)

        if form.is_valid() and all([
            skill_formset.is_valid(),
            exp_formset.is_valid(),
            edu_formset.is_valid(),
            proj_formset.is_valid(),
            ach_formset.is_valid(),
            cert_formset.is_valid()
        ]):
            with transaction.atomic():
                resume = form.save()
                skill_formset.instance = resume
                skill_formset.save()
                exp_formset.instance = resume
                exp_formset.save()
                edu_formset.instance = resume
                edu_formset.save()
                proj_formset.instance = resume
                proj_formset.save()
                ach_formset.instance = resume
                ach_formset.save()
                cert_formset.instance = resume
                cert_formset.save()
            return redirect('preview', id=resume.id)
        else:
            return render(request, 'form.html', {
                'form': form,
                'skill_formset': skill_formset,
                'exp_formset': exp_formset,
                'edu_formset': edu_formset,
                'proj_formset': proj_formset,
                'ach_formset': ach_formset,
                'cert_formset': cert_formset,
            })
    else:
        form = ResumeForm()
        skill_formset = SkillFormSet()
        exp_formset = ExperienceFormSet()
        edu_formset = EducationFormSet()
        proj_formset = ProjectFormSet()
        ach_formset = AchievementFormSet()
        cert_formset = CertificationFormSet()

    return render(request, 'form.html', {
        'form': form,
        'skill_formset': skill_formset,
        'exp_formset': exp_formset,
        'edu_formset': edu_formset,
        'proj_formset': proj_formset,
        'ach_formset': ach_formset,
        'cert_formset': cert_formset,
    })

def preview(request, id):
    resume = get_object_or_404(Resume, id=id)
    template_map = {
        't1': 't1.html',
        't2': 't2.html',
        't3': 't3.html',
        't4': 't4.html',
        't5': 't5.html',
        't6': 't6.html',
    }
    return render(request, template_map[resume.template], {'resume': resume, 'is_pdf': False})

def download_pdf(request, id):
    resume = get_object_or_404(Resume, id=id)
    pdf_template_map = {
        't1': 'pdf_t1.html',
        't2': 'pdf_t2.html',
        't3': 'pdf_t3.html',
        't4': 'pdf_t4.html',
        't5': 'pdf_t5.html',
        't6': 'pdf_t6.html',
    }
    template = get_template(pdf_template_map[resume.template])

    profile_url = request.build_absolute_uri(resume.profile_image.url) if resume.profile_image else ''
    signature_url = request.build_absolute_uri(resume.signature.url) if resume.signature else ''

    html = template.render({'resume': resume, 'profile_url': profile_url, 'signature_url': signature_url})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{resume.name}.pdf"'

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF', status=500)
    return response