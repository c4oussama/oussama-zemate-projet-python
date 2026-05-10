from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, Count, Q
from django.db.models.functions import ExtractYear
from django.contrib.auth.decorators import login_required, user_passes_test

from .models import Musique, Genre
from .forms import MusiqueForm


def est_admin(user):
    return user.is_staff


@login_required
def liste_musiques(request):
    recherche = request.GET.get('recherche')
    genre_id = request.GET.get('genre')

    musiques = Musique.objects.all().order_by('-date_sortie')
    genres = Genre.objects.all()

    if recherche:
        musiques = musiques.filter(
            Q(titre__icontains=recherche) |
            Q(artiste__nom_artiste__icontains=recherche)
        )

    if genre_id:
        musiques = musiques.filter(genre_id=genre_id)

    return render(request, 'musiques/liste.html', {
        'musiques': musiques,
        'genres': genres,
        'recherche': recherche,
        'genre_selectionne': genre_id,
    })


@login_required
def detail_musique(request, musique_id):
    musique = get_object_or_404(Musique, id=musique_id)
    return render(request, 'musiques/detail.html', {'musique': musique})


@login_required
@user_passes_test(est_admin)
def ajouter_musique(request):
    form = MusiqueForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('liste_musiques')

    return render(request, 'musiques/formulaire.html', {
        'form': form,
        'titre_page': 'Ajouter une musique'
    })


@login_required
@user_passes_test(est_admin)
def modifier_musique(request, musique_id):
    musique = get_object_or_404(Musique, id=musique_id)
    form = MusiqueForm(request.POST or None, instance=musique)

    if form.is_valid():
        form.save()
        return redirect('liste_musiques')

    return render(request, 'musiques/formulaire.html', {
        'form': form,
        'titre_page': 'Modifier une musique'
    })


@login_required
@user_passes_test(est_admin)
def supprimer_musique(request, musique_id):
    musique = get_object_or_404(Musique, id=musique_id)

    if request.method == 'POST':
        musique.delete()
        return redirect('liste_musiques')

    return render(request, 'musiques/confirmer_suppression.html', {'musique': musique})


@login_required
def statistiques(request):
    musiques = Musique.objects.all()
    nombre_musiques = musiques.count()
    duree_totale = musiques.aggregate(total=Sum('duree'))['total'] or 0

    regroupement_artiste = Musique.objects.values(
        'artiste__nom_artiste'
    ).annotate(
        nombre=Count('id'),
        duree_totale=Sum('duree')
    ).order_by('artiste__nom_artiste')

    regroupement_annee = Musique.objects.annotate(
        annee=ExtractYear('date_sortie')
    ).values(
        'annee'
    ).annotate(
        nombre=Count('id'),
        duree_totale=Sum('duree')
    ).order_by('-annee')

    return render(request, 'musiques/statistiques.html', {
        'nombre_musiques': nombre_musiques,
        'duree_totale': duree_totale,
        'regroupement_artiste': regroupement_artiste,
        'regroupement_annee': regroupement_annee,
    })


@login_required
def selection_musiques(request):
    musiques = Musique.objects.all().order_by('titre')
    musiques_selectionnees = []
    duree_selection = 0

    if request.method == 'POST':
        ids = request.POST.getlist('musiques')
        musiques_selectionnees = Musique.objects.filter(id__in=ids).order_by('titre')
        duree_selection = musiques_selectionnees.aggregate(total=Sum('duree'))['total'] or 0

    return render(request, 'musiques/selection.html', {
        'musiques': musiques,
        'musiques_selectionnees': musiques_selectionnees,
        'duree_selection': duree_selection,
    })
