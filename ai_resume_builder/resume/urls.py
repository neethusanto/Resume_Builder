from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_resume, name='home'),
    path('resumes/', views.resume_list, name='resume_list'),
    path('edit/<int:id>/', views.edit_resume, name='edit_resume'),
    path('delete/<int:id>/', views.delete_resume, name='delete_resume'),
    path('preview/<int:id>/', views.preview, name='preview'),
    path('download/<int:id>/', views.download_pdf, name='download'),
]
