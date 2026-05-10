from django.contrib import admin
from .models import Artiste, Genre, Musique


@admin.register(Artiste)
class ArtisteAdmin(admin.ModelAdmin):
    list_display = ('nom_artiste', 'nationalite')
    search_fields = ('nom_artiste', 'nationalite')


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('nom_genre',)
    search_fields = ('nom_genre',)


@admin.register(Musique)
class MusiqueAdmin(admin.ModelAdmin):
    list_display = ('titre', 'artiste', 'genre', 'duree', 'date_sortie')
    search_fields = ('titre', 'artiste__nom_artiste')
    list_filter = ('genre', 'artiste', 'date_sortie')
    ordering = ('-date_sortie',)
