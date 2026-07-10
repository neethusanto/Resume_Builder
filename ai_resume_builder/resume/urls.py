from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_resume, name='home'),
    path('preview/<int:id>/', views.preview, name='preview'),
    path('download/<int:id>/', views.download_pdf, name='download'),
]