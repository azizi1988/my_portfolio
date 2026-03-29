from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Project, Technology, Skill, Contact

@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    list_filter = ('category',)
    search_fields = ('name', 'name_ar')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'technologies')
    search_fields = ('title', 'title_ar')
    list_editable = ('order', 'is_active')
    filter_horizontal = ('technologies',)
    fieldsets = (
        (_('Français'), {
            'fields': ('title', 'subtitle', 'description', 'objective', 'features', 'results')
        }),
        (_('Arabe'), {
            'fields': ('title_ar', 'subtitle_ar', 'description_ar', 'objective_ar', 'features_ar', 'results_ar'),
            'classes': ('collapse',)
        }),
        (_('Médias'), {
            'fields': ('image', 'screenshot1', 'screenshot2')
        }),
        (_('Liens'), {
            'fields': ('project_url', 'github_url')
        }),
        (_('Organisation'), {
            'fields': ('technologies', 'order', 'is_active')
        }),
    )

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'level', 'order')
    list_filter = ('category',)
    list_editable = ('level', 'order')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_editable = ('is_read',)