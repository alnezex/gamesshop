from django.urls import path
from games.views import GameListView, GameDetailView



urlpatterns = [
    path('', GameListView.as_view(), name='homepage'),
    path('<slug:slug>/', GameDetailView.as_view(), name='game_detail')
]


