from django.shortcuts import render
from .models import PersonalInfo, Skill, Project, Experience, Education, Certification

def index(request):
    personal_info = PersonalInfo.objects.first()
    skills = Skill.objects.all()
    featured_projects = Project.objects.filter(featured=True).prefetch_related('images')[:3]
    experiences = Experience.objects.all()[:3]
    
    context = {
        'personal_info': personal_info,
        'skills': skills,
        'featured_projects': featured_projects,
        'experiences': experiences,
    }
    return render(request, 'portfolio/index.html', context)

def projects(request):
    projects = Project.objects.prefetch_related('images').all()
    context = {
        'projects': projects,
    }
    return render(request, 'portfolio/projects.html', context)

def cv(request):
    personal_info = PersonalInfo.objects.first()
    skills = Skill.objects.all()
    experiences = Experience.objects.all()
    education = Education.objects.all()
    certifications = Certification.objects.all()
    
    context = {
        'personal_info': personal_info,
        'skills': skills,
        'experiences': experiences,
        'education': education,
        'certifications': certifications,
    }
    return render(request, 'portfolio/cv.html', context)