from django import forms
from .models import Autor, Editora, Livro, Publica
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome']

class EditoraForm(forms.ModelForm):
    class Meta:
        model = Editora
        fields = ['nome']

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['ISBN', 'titulo', 'publicacao', 'preco', 'estoque', 'editora']

class PublicaForm(forms.ModelForm):
    class Meta:
        model = Publica
        fields = ['autor', 'livro']


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email")
