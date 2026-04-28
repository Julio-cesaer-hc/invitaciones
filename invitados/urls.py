from django.urls import path
from .views import InvitationView

app_name = 'invitations'

urlpatterns = [
    path('invitacion/<slug:slug>', InvitationView.as_view(), name='invitacion')
]