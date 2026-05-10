from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


class InscriptionForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''
        self.fields['username'].label = "Nom d'utilisateur"
        self.fields['password1'].label = 'Mot de passe'
        self.fields['password2'].label = 'Confirmation'


def home(request):
    return render(request, 'home.html')


def inscription(request):
    form = InscriptionForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('liste_musiques')

    return render(request, 'registration/inscription.html', {'form': form})
