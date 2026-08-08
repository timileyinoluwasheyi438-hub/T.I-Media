from django.contrib import admin
from .models import Project, Testimonial, Tool, PricingPackage, AboutInfo, SiteSettings


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'year', 'is_featured', 'order', 'created_at']
    list_filter = ['category', 'year', 'is_featured']
    search_fields = ['title', 'description', 'client']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['order', 'is_featured']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['author_name', 'author_role', 'is_featured', 'order']
    list_filter = ['is_featured']
    search_fields = ['author_name', 'quote']
    list_editable = ['order', 'is_featured']


@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']
    search_fields = ['name']


@admin.register(PricingPackage)
class PricingPackageAdmin(admin.ModelAdmin):
    list_display = ['title', 'duration', 'price', 'is_featured', 'order']
    list_filter = ['is_featured']
    list_editable = ['order', 'is_featured']


@admin.register(AboutInfo)
class AboutInfoAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'updated_at']


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_title', 'email', 'whatsapp_number', 'updated_at']
