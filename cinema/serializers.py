from rest_framework import serializers
from .models import Movie, Theater, Screen, ShowTime

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'


class TheaterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Theater
        fields = '__all__'


class ScreenSerializer(serializers.ModelSerializer):
    theater = serializers.PrimaryKeyRelatedField(queryset=Theater.objects.all())
    class Meta:
        model = Screen
        fields = '__all__'


class ShowTimeSerializer(serializers.ModelSerializer):
    screen = serializers.PrimaryKeyRelatedField(queryset=Screen.objects.all())
    movie = serializers.PrimaryKeyRelatedField(queryset=Movie.objects.all())

    class Meta:
        model = ShowTime
        fields = '__all__'
