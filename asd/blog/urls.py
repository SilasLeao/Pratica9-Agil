from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .api_views import (
    AutorListCreateAPIView, AutorRetrieveUpdateDeleteAPIView,
    EditoraListCreateAPIView, EditoraRetrieveUpdateDeleteAPIView
)

urlpatterns = [
    path("", views.hello, name="blog_hello"),
    path("eco/<str:text>", views.eco, name="blog_eco"),
    path("info", views.info, name="blog_info"),
    path("home", views.home, name="blog_home"),
    path("contato/<str:phone>", views.contato, name="blog_contato"),
    path("about", views.about, name="blog_about"),

    path('autor/', views.autor_list, name='blog_autor_list'),
    path('autor/create/', views.autor_create, name='blog_autor_create'),
    path('autor/update/<int:pk>/', views.autor_update, name='blog_autor_update'),
    path('autor/delete/<int:pk>/', views.autor_delete, name='blog_autor_delete'),
    path('editora/', views.editora_list, name='blog_editora_list'),
    path('editora/create/', views.editora_create, name='blog_editora_create'),
    path('editora/update/<int:pk>/', views.editora_update, name='blog_editora_update'),
    path('editora/delete/<int:pk>/', views.editora_delete, name='blog_editora_delete'),
    path('livro/', views.livro_list, name='blog_livro_list'),
    path('livro/create/', views.livro_create, name='blog_livro_create'),
    path('livro/update/<int:pk>/', views.livro_update, name='blog_livro_update'),
    path('livro/delete/<int:pk>/', views.livro_delete, name='blog_livro_delete'),
    path('publica/', views.publica_list, name='blog_publica_list'),
    path('publica/create/', views.publica_create, name='blog_publica_create'),
    path('publica/update/<int:pk>/', views.publica_update, name='blog_publica_update'),
    path('publica/delete/<int:pk>/', views.publica_delete, name='blog_publica_delete'),

    path("signup/", views.signup_view, name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="blog/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="blog_livro_list"), name="logout"),


    path("api/autores/", AutorListCreateAPIView.as_view(), name="api_autor_list_create"),
    path("api/autores/<int:pk>/", AutorRetrieveUpdateDeleteAPIView.as_view(), name="api_autor_detail"),
    path("api/editoras/", EditoraListCreateAPIView.as_view(), name="api_editora_list_create"),
    path("api/editoras/<int:pk>/", EditoraRetrieveUpdateDeleteAPIView.as_view(), name="api_editora_detail")

]