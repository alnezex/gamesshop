from django.shortcuts import render
from django.views.generic import ListView, DetailView
from games.models import Game
from django.contrib.auth.mixins import LoginRequiredMixin

class GameDetailView(LoginRequiredMixin,DetailView):   # детальная запись
    model = Game
    template_name = 'games/detail.html'
    context_object_name = 'game'

# def get_detail_info(request, slug):  
#     games = Game.objects.all()
#     for i in games:
#         if i.slug == slug:
#             game = i 
#             break
#     return render(request, 'games/detail.html', {'game': game})

class GameListView(ListView):    
    model = Game
    template_name = 'games/main.html'
    context_object_name = 'games_list'






