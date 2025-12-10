from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.views import View
from django.core.paginator import Paginator
from datetime import date
from .models import Autor, Editora, Livro, Publica
from .forms import AutorForm, EditoraForm, LivroForm, PublicaForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from django.contrib.auth.decorators import login_required, permission_required

def hello(request):
    return HttpResponse('Bem-vindo ao meu blog!')

def eco(request, text):
    return HttpResponse(f"Você digitou: {text}")

def info(request):
    data = {
    "disciplina": "RAD",
     "framework": "Django",
     "semestre": "2025.2"
    }
    return JsonResponse(data)

def home(request):
    context = {
        "user": "silAs",
        "number": 10,
        "is_logged_in": True,
        "age": 21,
        "role": "admin",
        "products": [
            {"nome": "Laranja", "preco": 1.50},
            {"nome": "Maçã", "preco": 2.00},
            {"nome": "Kiwi", "preco": 2.50}
        ]

    }
    return render(request, "blog/home.html", context)

def contato(request, phone):
        context = {
            "phone": phone
        }
        return render(request, "blog/contato.html", context)

def about(request):
     return render(request, "blog/about.html")

def autor_list(request):
    autores = Autor.objects.all()
    return render(request, 'blog/autor_list.html', {'autores': autores})

def autor_create(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog_autor_list')
    else:
        form = AutorForm()
    return render(request, 'blog/autor_form.html', {'form': form})

def autor_update(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect('blog_autor_list')
    else:
        form = AutorForm(instance=autor)
    return render(request, 'blog/autor_form.html', {'form': form})

def autor_delete(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    autor.delete()
    return redirect('blog_autor_list')

def editora_list(request):
    editoras = Editora.objects.all()
    return render(request, 'blog/editora_list.html', {'editoras': editoras})

def editora_create(request):
    if request.method == 'POST':
        form = EditoraForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog_editora_list')
    else:
        form = EditoraForm()
    return render(request, 'blog/editora_form.html', {'form': form})

def editora_update(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    if request.method == 'POST':
        form = EditoraForm(request.POST, instance=editora)
        if form.is_valid():
            form.save()
            return redirect('blog_editora_list')
    else:
        form = EditoraForm(instance=editora)
    return render(request, 'blog/editora_form.html', {'form': form})

def editora_delete(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    editora.delete()
    return redirect('blog_editora_list')

def livro_list(request):
    livros = Livro.objects.all().order_by("id")
    paginator = Paginator(livros, 10)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj
    }

    return render(request, "blog/livro_list.html", context)

@login_required
@permission_required("blog.add_livro", raise_exception=True)
def livro_create(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog_livro_list')
    else:
        form = LivroForm()
    return render(request, 'blog/livro_form.html', {'form': form})


@login_required
@permission_required("blog.change_livro", raise_exception=True)
def livro_update(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return redirect('blog_livro_list')
    else:
        form = LivroForm(instance=livro)
    return render(request, 'blog/livro_form.html', {'form': form})


@login_required
@permission_required("blog.delete_livro", raise_exception=True)
def livro_delete(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    livro.delete()
    return redirect('blog_livro_list')

def publica_list(request):
    publicas = Publica.objects.all()
    return render(request, 'blog/publica_list.html', {'publicas': publicas})

def publica_create(request):
    if request.method == 'POST':
        form = PublicaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog_publica_list')
    else:
        form = PublicaForm()
    return render(request, 'blog/publica_form.html', {'form': form})

def publica_update(request, pk):
    publica = get_object_or_404(Publica, pk=pk)
    if request.method == 'POST':
        form = PublicaForm(request.POST, instance=publica)
        if form.is_valid():
            form.save()
            return redirect('blog_publica_list')
    else:
        form = PublicaForm(instance=publica)
    return render(request, 'blog/publica_form.html', {'form': form})

def publica_delete(request, pk):
    publica = get_object_or_404(Publica, pk=pk)
    publica.delete()
    return redirect('blog_publica_list')

def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # loga automaticamente após cadastro
            return redirect("blog_livro_list")
    else:
        form = SignUpForm()

    return render(request, "blog/signup.html", {"form": form})
