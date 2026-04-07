from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import JsonResponse
from app.models import Pomodoro
import json

def getAllUserTags(request, username):
    pass

def getAllUserPomosDates(request, username):
    pass

def getAllUserPomodoros(request, username):
    pass

def getSettings(request, token):
    pass

def create(request, token):
    pass

def updateDelete(request, token, pomodoro_id):
    pass

def updateTags(request, token, tag_to_replace):
    pass

def updateSettings(request, token):
    pass

def getAllPomodoros(request):
    """
    Returns paginated results for the leaderboard tab.
    Accepts 'page' query parameter (default 1).
    """
    page = request.GET.get('page', 1)
    per_page = 20
    
    queryset = Pomodoro.objects.all().order_by('-id')
    paginator = Paginator(queryset, per_page)
    
    try:
        page_obj = paginator.page(page)
    except (EmptyPage, PageNotAnInteger):
        page_obj = paginator.page(1)
        
    results = list(page_obj.object_list.values())
    
    return JsonResponse({
        'data': results,
        'currentPage': page_obj.number,
        'totalPages': paginator.num_pages,
        'hasNext': page_obj.has_next(),
        'hasPrevious': page_obj.has_previous()
    })
