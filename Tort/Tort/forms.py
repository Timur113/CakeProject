from django import forms
from .models import Event, Team

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'guests', 'budget', 'description', 'date']

class TeamEventForm(forms.Form):
    class Meta:
        model = Team
        field = ["name", "event"]

    team = forms.ModelChoiceField(queryset=Team.objects.all(), label="Выберите команду")
    event = forms.ModelChoiceField(queryset=Event.objects.all(), label="Выберите мероприятие")