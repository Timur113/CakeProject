from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import EventForm, TeamEventForm
from django.http import  HttpResponse
from .models import Team, Event
from django.utils.dateparse import parse_date




@login_required
def event_create_view(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = EventForm()
    return render(request, "event_form.html", {'form': form})

def logout_now(request):
    return HttpResponse("<h1>Вы вышли с аккаунта</h1>Приходи ещё")

def assign_team_event(request):
    if request.method == 'POST':
        form = TeamEventForm(request.POST)
        if form.is_valid():
            # Получаем выбранные объекты формы (получены из forms.py)
            team = form.cleaned_data['team']
            event = form.cleaned_data['event']
            
            # Привязываем мероприятие к команде
            team.event = event  # Привязка мероприятия к команде
            team.save()  # Сохранение изменений в базе данных
            
            return redirect('event_list')  # Замените 'success' на вашу целевую страницу
    else:
        form = TeamEventForm()
    return render(request, 'team_form.html', {'form': form})

def event_list(request):
    query = request.GET.get("date")

    if query:
        date = parse_date(query)
        events = Event.objects.filter(date=date)
    else:
        events = Event.objects.all()

    return render(request, "event_list.html", {"events": events})

