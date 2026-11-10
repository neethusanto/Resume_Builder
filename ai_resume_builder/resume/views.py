import os
from django.shortcuts import render, redirect, get_object_or_404
from django.template.loader import get_template
from django.http import HttpResponse, Http404
from django.db import transaction
from django.conf import settings
from PIL import Image, ImageDraw

try:
    from xhtml2pdf import pisa
except ImportError:
    pisa = None

from .models import Resume
from .forms import (
    ResumeForm, SkillFormSet, ExperienceFormSet,
    EducationFormSet, ProjectFormSet, AchievementFormSet, CertificationFormSet
)

def get_circular_avatar(image_path, resume_id, size=240):
    """Generate a clean circular PNG avatar for xhtml2pdf rendering."""
    try:
        if not image_path or not os.path.isfile(image_path):
            return ''
        cache_dir = os.path.join(settings.MEDIA_ROOT, 'cached_avatars')
        os.makedirs(cache_dir, exist_ok=True)
        out_filename = f'circle_{resume_id}_{os.path.basename(image_path)}.png'
        out_path = os.path.join(cache_dir, out_filename)

        if os.path.isfile(out_path):
            return out_path

        img = Image.open(image_path).convert("RGBA")
        w, h = img.size
        min_dim = min(w, h)
        left = (w - min_dim) // 2
        top = (h - min_dim) // 2
        img = img.crop((left, top, left + min_dim, top + min_dim))
        img = img.resize((size, size), Image.Resampling.LANCZOS)

        # Draw anti-aliased circle mask
        mask = Image.new("L", (size, size), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, size, size), fill=255)

        result = Image.new("RGBA", (size, size), (255, 255, 255, 0))
        result.paste(img, (0, 0), mask=mask)
        result.save(out_path, "PNG")
        return out_path
    except Exception:
        return image_path

def link_callback(uri, rel):
    """
    Convert HTML URIs to absolute system paths so xhtml2pdf can access those resources
    """
    sUrl = getattr(settings, 'STATIC_URL', '/static/')
    sRoot = getattr(settings, 'STATIC_ROOT', '') or os.path.join(settings.BASE_DIR, 'static')
    mUrl = getattr(settings, 'MEDIA_URL', '/media/')
    mRoot = getattr(settings, 'MEDIA_ROOT', '') or os.path.join(settings.BASE_DIR, 'media')

    if uri.startswith(mUrl):
        path = os.path.join(mRoot, uri.replace(mUrl, '', 1))
    elif uri.startswith(sUrl):
        path = os.path.join(sRoot, uri.replace(sUrl, '', 1))
    else:
        return uri

    if not os.path.isfile(path):
        return uri
    return path


def resume_list(request):
    """List all created resumes."""
    resumes = Resume.objects.all().order_by('-id')
    return render(request, 'resume_list.html', {'resumes': resumes})


def create_resume(request):
    """Create a new resume with inline formsets."""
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
        form = ResumeForm()
        skill_formset = SkillFormSet()
        exp_formset = ExperienceFormSet()
        edu_formset = EducationFormSet()
        proj_formset = ProjectFormSet()
        ach_formset = AchievementFormSet()
        cert_formset = CertificationFormSet()

    return render(request, 'form.html', {
        'form': form,
        'is_edit': False,
        'skill_formset': skill_formset,
        'exp_formset': exp_formset,
        'edu_formset': edu_formset,
        'proj_formset': proj_formset,
        'ach_formset': ach_formset,
        'cert_formset': cert_formset,
    })


def edit_resume(request, id):
    """Edit an existing resume with inline formsets."""
    resume = get_object_or_404(Resume, id=id)
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES, instance=resume)
        skill_formset = SkillFormSet(request.POST, instance=resume)
        exp_formset = ExperienceFormSet(request.POST, instance=resume)
        edu_formset = EducationFormSet(request.POST, instance=resume)
        proj_formset = ProjectFormSet(request.POST, instance=resume)
        ach_formset = AchievementFormSet(request.POST, instance=resume)
        cert_formset = CertificationFormSet(request.POST, instance=resume)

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
                skill_formset.save()
                exp_formset.save()
                edu_formset.save()
                proj_formset.save()
                ach_formset.save()
                cert_formset.save()
            return redirect('preview', id=resume.id)
    else:
        form = ResumeForm(instance=resume)
        skill_formset = SkillFormSet(instance=resume)
        exp_formset = ExperienceFormSet(instance=resume)
        edu_formset = EducationFormSet(instance=resume)
        proj_formset = ProjectFormSet(instance=resume)
        ach_formset = AchievementFormSet(instance=resume)
        cert_formset = CertificationFormSet(instance=resume)

    return render(request, 'form.html', {
        'form': form,
        'resume': resume,
        'is_edit': True,
        'skill_formset': skill_formset,
        'exp_formset': exp_formset,
        'edu_formset': edu_formset,
        'proj_formset': proj_formset,
        'ach_formset': ach_formset,
        'cert_formset': cert_formset,
    })


def delete_resume(request, id):
    """Delete a resume."""
    resume = get_object_or_404(Resume, id=id)
    if request.method == 'POST':
        resume.delete()
        return redirect('resume_list')
    return redirect('preview', id=id)


def preview(request, id):
    """Preview resume with selected template."""
    resume = get_object_or_404(Resume, id=id)
    template_map = {
        't1': 't1.html',
        't2': 't2.html',
        't3': 't3.html',
        't4': 't4.html',
        't5': 't5.html',
        't6': 't6.html',
    }
    template_name = template_map.get(resume.template, 't1.html')
    return render(request, template_name, {'resume': resume, 'is_pdf': False})


def download_pdf(request, id):
    """Generate and download PDF for the resume."""
    resume = get_object_or_404(Resume, id=id)
    pdf_template_map = {
        't1': 'pdf_t1.html',
        't2': 'pdf_t2.html',
        't3': 'pdf_t3.html',
        't4': 'pdf_t4.html',
        't5': 'pdf_t5.html',
        't6': 'pdf_t6.html',
    }
    template_name = pdf_template_map.get(resume.template, 'pdf_t1.html')
    template = get_template(template_name)

    # Resolve local disk paths for images
    raw_profile_path = ''
    if resume.profile_image and hasattr(resume.profile_image, 'path') and os.path.isfile(resume.profile_image.path):
        raw_profile_path = resume.profile_image.path

    # Use circular avatar for xhtml2pdf to render authentic round photo
    profile_path = get_circular_avatar(raw_profile_path, resume.id) if raw_profile_path else ''

    signature_path = ''
    if resume.signature and hasattr(resume.signature, 'path') and os.path.isfile(resume.signature.path):
        signature_path = resume.signature.path

    context = {
        'resume': resume,
        'profile_path': profile_path,
        'signature_path': signature_path,
        'profile_url': resume.profile_image.url if resume.profile_image else '',
        'signature_url': resume.signature.url if resume.signature else '',
    }

    if pisa is None:
        # Fallback if xhtml2pdf is not available: render printable view
        return render(request, template_name, context)

    html = template.render(context)
    response = HttpResponse(content_type='application/pdf')
    safe_name = ''.join(c for c in resume.name if c.isalnum() or c in (' ', '_', '-')).strip() or 'resume'
    response['Content-Disposition'] = f'attachment; filename="{safe_name}.pdf"'

    pisa_status = pisa.CreatePDF(html, dest=response, link_callback=link_callback)
    if pisa_status.err:
        return HttpResponse('Error generating PDF', status=500)
    return response
