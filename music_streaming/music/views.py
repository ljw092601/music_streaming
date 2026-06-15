from django.shortcuts import render, redirect
from .forms import SongForm
from .models import Song
from rest_framework.generics import ListAPIView
from .serializers import SongSerializer
from rest_framework.response import Response
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

class SongListView(ListAPIView):
    queryset = Song.objects.all()
    serializer_class = SongSerializer

def upload_song(request):
    if request.method == 'POST':
        form = SongForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('song_list')
    else:
        form = SongForm()
    return render(request, 'upload_song.html', {'form': form})

def song_list(request):
    songs = Song.objects.all()
    return render(request, 'song_list.html', {'songs': songs})

def search_songs(request):
    if request.method == 'GET':
        query = request.GET.get('q', None)
        if query:
            songs = Song.objects.filter(title__icontains=query) | Song.objects.filter(artist__name__icontains=query) | Song.objects.filter(album__title__icontains=query)
        else:
            songs = Song.objects.all()
        serializer = SongSerializer(songs, many=True)
        return JsonResponse(serializer.data, safe=False)
    return JsonResponse({"error": "Invalid request method."}, status=400)