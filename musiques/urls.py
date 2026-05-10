from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_musiques, name='liste_musiques'),
    path('ajouter/', views.ajouter_musique, name='ajouter_musique'),
    path('statistiques/', views.statistiques, name='statistiques'),
    path('selection/', views.selection_musiques, name='selection_musiques'),
    path('<int:musique_id>/', views.detail_musique, name='detail_musique'),
    path('modifier/<int:musique_id>/', views.modifier_musique, name='modifier_musique'),
    path('supprimer/<int:musique_id>/', views.supprimer_musique, name='supprimer_musique'),
]
