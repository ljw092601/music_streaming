from django.urls import path
from . import views
from .views import SongListView
from .views import search_songs

urlpatterns = [
    path('upload/', views.upload_song, name='upload_song'),
    path('', views.song_list, name='song_list'),
    path('api/songs/', SongListView.as_view(), name='song-list'),
    path('search/', search_songs, name='search-songs'),
]
