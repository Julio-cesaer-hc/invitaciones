from django.shortcuts import render
from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404
from .models import InvitadoModel
# Create your views here.

class InvitationView(TemplateView):
    template_name="invitacion.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        slug_url = self.kwargs.get('slug')
        context['invitado'] = get_object_or_404(InvitadoModel, slug=slug_url)
        
        return context