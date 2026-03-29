from django.db import models
from django.utils.translation import gettext_lazy as _
from ckeditor.fields import RichTextField

class Technology(models.Model):
    name = models.CharField(_('Nom'), max_length=100)
    name_ar = models.CharField(_('Nom (Arabe)'), max_length=100, blank=True)
    icon = models.CharField(_('Icône'), max_length=50, blank=True)
    category = models.CharField(_('Catégorie'), max_length=50, choices=[
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('database', 'Database'),
        ('devops', 'DevOps'),
        ('other', 'Other'),
    ])
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _('Technologie')
        verbose_name_plural = _('Technologies')

class Project(models.Model):
    title = models.CharField(_('Titre'), max_length=200)
    title_ar = models.CharField(_('Titre (Arabe)'), max_length=200, blank=True)
    subtitle = models.CharField(_('Sous-titre'), max_length=300, blank=True)
    subtitle_ar = models.CharField(_('Sous-titre (Arabe)'), max_length=300, blank=True)
    
    description = RichTextField(_('Description'))
    description_ar = RichTextField(_('Description (Arabe)'), blank=True)
    
    objective = RichTextField(_('Objectif'), blank=True)
    objective_ar = RichTextField(_('Objectif (Arabe)'), blank=True)
    
    technologies = models.ManyToManyField(Technology, verbose_name=_('Technologies'))
    
    features = models.TextField(_('Fonctionnalités'), help_text="Liste des fonctionnalités séparées par des virgules")
    features_ar = models.TextField(_('Fonctionnalités (Arabe)'), blank=True)
    
    results = models.TextField(_('Résultats'), blank=True)
    results_ar = models.TextField(_('Résultats (Arabe)'), blank=True)
    
    image = models.ImageField(_('Image'), upload_to='projects/', blank=True, null=True)
    screenshot1 = models.ImageField(_('Capture 1'), upload_to='projects/screenshots/', blank=True, null=True)
    screenshot2 = models.ImageField(_('Capture 2'), upload_to='projects/screenshots/', blank=True, null=True)
    
    project_url = models.URLField(_('Lien du projet'), blank=True)
    github_url = models.URLField(_('Lien GitHub'), blank=True)
    
    order = models.IntegerField(_('Ordre'), default=0)
    is_active = models.BooleanField(_('Actif'), default=True)
    
    created_at = models.DateTimeField(_('Date de création'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Date de mise à jour'), auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = _('Projet')
        verbose_name_plural = _('Projets')
        ordering = ['order', '-created_at']

class Skill(models.Model):
    name = models.CharField(_('Nom'), max_length=100)
    name_ar = models.CharField(_('Nom (Arabe)'), max_length=100, blank=True)
    level = models.IntegerField(_('Niveau'), default=80, help_text="Niveau en pourcentage")
    icon = models.CharField(_('Icône'), max_length=50, blank=True)
    category = models.CharField(_('Catégorie'), max_length=50, choices=[
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('database', 'Database'),
        ('tools', 'Tools & DevOps'),
        ('soft', 'Soft Skills'),
    ])
    order = models.IntegerField(_('Ordre'), default=0)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _('Compétence')
        verbose_name_plural = _('Compétences')
        ordering = ['order']

class Contact(models.Model):
    name = models.CharField(_('Nom'), max_length=200)
    email = models.EmailField(_('Email'))
    subject = models.CharField(_('Sujet'), max_length=300)
    message = models.TextField(_('Message'))
    created_at = models.DateTimeField(_('Date'), auto_now_add=True)
    is_read = models.BooleanField(_('Lu'), default=False)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
    
    class Meta:
        verbose_name = _('Contact')
        verbose_name_plural = _('Contacts')
        ordering = ['-created_at']