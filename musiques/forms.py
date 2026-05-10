from django import forms
from .models import Musique


class MusiqueForm(forms.ModelForm):
    class Meta:
        model = Musique
        fields = ['titre', 'artiste', 'genre', 'duree', 'date_sortie']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'artiste': forms.Select(attrs={'class': 'form-control'}),
            'genre': forms.Select(attrs={'class': 'form-control'}),
            'duree': forms.NumberInput(attrs={'class': 'form-control'}),
            'date_sortie': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
