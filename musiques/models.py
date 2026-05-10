from django.db import models


class Artiste(models.Model):
    nom_artiste = models.CharField(max_length=200)
    biographie = models.TextField()
    nationalite = models.CharField(max_length=100)

    def __str__(self):
        return self.nom_artiste


class Genre(models.Model):
    nom_genre = models.CharField(max_length=100)

    def __str__(self):
        return self.nom_genre


class Musique(models.Model):
    titre = models.CharField(max_length=200)
    artiste = models.ForeignKey(Artiste, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    duree = models.IntegerField(help_text='Durée en secondes')
    date_sortie = models.DateField()

    def __str__(self):
        return self.titre

    def duree_minutes(self):
        minutes = self.duree // 60
        secondes = self.duree % 60
        return f'{minutes} min {secondes} s'

    def largeur_barre(self):
        if self.duree >= 300:
            return 100
        if self.duree <= 60:
            return 20
        return int(self.duree * 100 / 300)
