from django.db import models

class Resume(models.Model):
    TEMPLATE_CHOICES = [
        ('t1', 'Classic'),
        ('t2', 'Modern'),
        ('t3', 'Minimal'),
        ('t4', 'Dark'),
        ('t5', 'Creative'),
        ('t6', 'Professional Split'),   # new
    ]
    COLOR_CHOICES = [
        ('#2c3e50', 'Navy'),
        ('#3498db', 'Blue'),
        ('#e74c3c', 'Red'),
        ('#27ae60', 'Green'),
        ('#8e44ad', 'Purple'),
        ('#f39c12', 'Orange'),
        ('#1abc9c', 'Teal'),
    ]

    name = models.CharField(max_length=100)
    job_role = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    summary = models.TextField()
    template = models.CharField(max_length=10, choices=TEMPLATE_CHOICES, default='t1')
    color = models.CharField(max_length=20, choices=COLOR_CHOICES, default='#2c3e50')
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    signature = models.ImageField(upload_to='signatures/', blank=True, null=True)

    def __str__(self):
        return self.name

class Skill(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)

class Experience(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)
    description = models.TextField()

class Education(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='educations')
    degree = models.CharField(max_length=100)
    college = models.CharField(max_length=100)
    year = models.CharField(max_length=10)

class Project(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='projects')
    name = models.CharField(max_length=100)
    description = models.TextField()
    tech = models.CharField(max_length=200)

class Achievement(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='achievements')
    text = models.CharField(max_length=200)

class Certification(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='certifications')
    name = models.CharField(max_length=200)