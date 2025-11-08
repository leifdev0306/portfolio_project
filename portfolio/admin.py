from django.contrib import admin
from .models import PersonalInfo, Skill, Project, ProjectImage, Experience, Education, Certification

@admin.register(PersonalInfo)
class PersonalInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email']
    fieldsets = (
        ('Información Personal', {
            'fields': ('name', 'title', 'profile_picture')
        }),
        ('Información de Contacto', {
            'fields': ('email', 'phone', 'location')
        }),
        ('Biografía', {
            'fields': ('about_me',)
        }),
        ('Redes Sociales', {
            'fields': ('linkedin_url', 'github_url', 'website_url')
        }),
    )

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ['image', 'caption', 'order']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'technologies', 'featured', 'date_completed', 'order']
    list_filter = ['featured', 'date_completed']
    list_editable = ['featured', 'order']
    search_fields = ['title', 'description']
    inlines = [ProjectImageInline]

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['category']
    list_editable = ['proficiency', 'order']

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['position', 'company', 'start_date', 'end_date', 'current']
    list_filter = ['company', 'current']
    search_fields = ['position', 'company']

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['degree', 'institution', 'start_date', 'end_date', 'current']
    list_filter = ['institution', 'current']
    search_fields = ['degree', 'institution']

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['name', 'issuing_organization', 'issue_date', 'expiration_date']
    list_filter = ['issuing_organization']
    search_fields = ['name', 'issuing_organization']