from rest_framework import generics
from .models import Autor, Editora
from .serializers import AutorSerializer, EditoraSerializer

class AutorListCreateAPIView(generics.ListCreateAPIView):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


class AutorRetrieveUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer

class EditoraListCreateAPIView(generics.ListCreateAPIView):
    queryset = Editora.objects.all()
    serializer_class = EditoraSerializer


class EditoraRetrieveUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Editora.objects.all()
    serializer_class = EditoraSerializer
