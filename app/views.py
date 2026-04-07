from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Pomodoro, UserSettings
from .forms import ProfileForm
from .helpers import saveSettings
import datetime

@login_required
def index(request):
    user = request.user
    try:
        settings = user.settings
    except UserSettings.DoesNotExist:
        settings = UserSettings.objects.create(user=user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            saveSettings(form.cleaned_data, user)
            return redirect('index')
    else:
        form = ProfileForm(initial={
            'shortBreak': settings.shortBreak,
            'longBreak': settings.longBreak,
            'theme': settings.theme,
            'startSound': settings.startSound,
            'stopSound': settings.stopSound,
            'timezone': settings.timezone
        })

    # Fetch all distinct years where the user has recorded pomodoros
    years = list(
        Pomodoro.objects.filter(user=user)
        .values_list('date__year', flat=True)
        .distinct()
        .order_by('-date__year')
    )
    
    # Fallback to current year if no pomodoros exist yet
    if not years:
        years = [datetime.datetime.now().year]

    context = {
        'settings': settings,
        'form': form,
        'available_years': years
    }
    return render(request, 'app/index.html', context)