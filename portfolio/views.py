from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Project, Testimonial, Tool, PricingPackage, AboutInfo, SiteSettings

from .forms import ContactForm



def get_site_settings():
    settings, _ = SiteSettings.objects.get_or_create(pk=1)
    return settings


def home(request):
    context = {'site_settings': get_site_settings()}
    context['featured_projects'] = Project.objects.filter(is_featured=True)[:3]
    context['testimonials'] = Testimonial.objects.filter(is_featured=True)[:3]
    return render(request, 'portfolio/index.html', context)


def about(request):
    context = {'site_settings': get_site_settings()}
    about_info, _ = AboutInfo.objects.get_or_create(pk=1)
    context['about'] = about_info
    context['tools'] = Tool.objects.all()
    return render(request, 'portfolio/about.html', context)


def work(request):
    context = {'site_settings': get_site_settings()}
    category = request.GET.get('category', '')
    projects = Project.objects.all()
    if category:
        projects = projects.filter(category=category)
    context['projects'] = projects
    context['categories'] = Project.CATEGORY_CHOICES
    context['active_category'] = category
    return render(request, 'portfolio/work.html', context)


def work_detail(request, slug):
    context = {'site_settings': get_site_settings()}
    project = get_object_or_404(Project, slug=slug)
    context['project'] = project
    context['related_projects'] = Project.objects.filter(
        category=project.category
    ).exclude(id=project.id)[:2]
    return render(request, 'portfolio/work_detail.html', context)


def pricing(request):
    context = {'site_settings': get_site_settings()}
    context['packages'] = PricingPackage.objects.all()
    return render(request, 'portfolio/pricing.html', context)


def contact(request):
    context = {'site_settings': get_site_settings()}
    return render(request, 'portfolio/contact.html', context)
