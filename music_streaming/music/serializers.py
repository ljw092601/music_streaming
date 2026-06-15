# music/serializers.py

from rest_framework import serializers
from .models import Song, Artist

class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = '__all__'

class SongSerializer(serializers.ModelSerializer):
    artist = ArtistSerializer(read_only=True)
    album = serializers.StringRelatedField()  # Assuming album has a __str__ method

    class Meta:
        model = Song
        fields = '__all__'
