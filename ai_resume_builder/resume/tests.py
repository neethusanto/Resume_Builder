from django.test import TestCase, Client
from django.urls import reverse
from resume.models import Resume, Skill, Experience, Education, Project, Achievement, Certification
from resume.templatetags.resume_filters import splitlines_filter

class ResumeBuilderTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.resume = Resume.objects.create(
            name='Jane Developer',
            job_role='Full Stack Engineer',
            email='jane@example.com',
            phone='+1 555-0199',
            linkedin='https://linkedin.com/in/janedev',
            github='https://github.com/janedev',
            summary='Passionate engineer with experience in Python and React.',
            template='t1',
            color='#2c3e50'
        )
        self.skill = Skill.objects.create(resume=self.resume, name='Python')
        self.exp = Experience.objects.create(
            resume=self.resume,
            company='Tech Inc',
            role='Software Engineer',
            duration='2022 - Present',
            description='Built microservices\nOptimized database queries'
        )
        self.edu = Education.objects.create(
            resume=self.resume,
            degree='B.S. in Computer Science',
            college='MIT',
            year='2018 - 2022'
        )
        self.proj = Project.objects.create(
            resume=self.resume,
            name='Resume Builder',
            tech='Django, SQLite',
            description='A dynamic web application to create resumes'
        )
        self.ach = Achievement.objects.create(
            resume=self.resume,
            text='1st place in regional hackathon'
        )
        self.cert = Certification.objects.create(
            resume=self.resume,
            name='AWS Certified Cloud Practitioner'
        )

    def test_resume_list_view(self):
        response = self.client.get(reverse('resume_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jane Developer')
        self.assertContains(response, 'Full Stack Engineer')

    def test_create_resume_get(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Build Your Professional Resume')

    def test_preview_all_templates(self):
        for tpl in ['t1', 't2', 't3', 't4', 't5', 't6']:
            self.resume.template = tpl
            self.resume.save()
            response = self.client.get(reverse('preview', args=[self.resume.id]))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'Jane Developer')

    def test_download_pdf_all_templates(self):
        for tpl in ['t1', 't2', 't3', 't4', 't5', 't6']:
            self.resume.template = tpl
            self.resume.save()
            response = self.client.get(reverse('download', args=[self.resume.id]))
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response['Content-Type'], 'application/pdf')
            self.assertTrue(len(response.content) > 1000)

    def test_edit_resume_get(self):
        response = self.client.get(reverse('edit_resume', args=[self.resume.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Edit Resume')
        self.assertContains(response, 'Jane Developer')

    def test_delete_resume(self):
        response = self.client.post(reverse('delete_resume', args=[self.resume.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Resume.objects.filter(id=self.resume.id).exists())

    def test_splitlines_filter(self):
        text = "First bullet\n\nSecond bullet  \n  Third bullet"
        lines = splitlines_filter(text)
        self.assertEqual(lines, ["First bullet", "Second bullet", "Third bullet"])
        self.assertEqual(splitlines_filter(""), [])
        self.assertEqual(splitlines_filter(None), [])
