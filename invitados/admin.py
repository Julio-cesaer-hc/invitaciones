from django.contrib import admin
from .models import InvitadoModel
# Register your models here.

class InvitationAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug')
admin.site.register(InvitadoModel, InvitationAdmin)