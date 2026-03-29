from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, DetailView
from django.contrib import messages
from django.utils.translation import gettext as _
from django.core.mail import send_mail
from django.conf import settings

from .models import Project, Skill, Technology
from .forms import ContactForm

class IndexView(TemplateView):
    template_name = 'index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['projects'] = Project.objects.filter(is_active=True)[:6]
        context['skills'] = Skill.objects.all()
        context['technologies'] = Technology.objects.all()
        context['contact_form'] = ContactForm()
        return context
    
    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            messages.success(request, _('Votre message a été envoyé avec succès !'))
        else:
            messages.error(request, _('Erreur lors de l\'envoi du message.'))
        
        context = self.get_context_data()
        context['contact_form'] = form
        return render(request, self.template_name, context)

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'project_detail.html'
    context_object_name = 'project'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object:
            similar = Project.objects.filter(
                technologies__in=self.object.technologies.all(),
                is_active=True
            ).exclude(id=self.object.id).distinct()[:3]
            context['similar_projects'] = similar
        return context