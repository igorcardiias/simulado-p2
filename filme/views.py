from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Filme

class FilmeListView(ListView):
    model = Filme                                   # Modelo a ser listado
    template_name = "filmes/filme_list.html"        # Caminho do template
    context_object_name = "filmes"                   # Nome usado no template

class FilmeCreateView(CreateView):
    model = Filme
    fields = ["titulo", "diretor", "nota"   ]          # Campos do formulário
    success_url = reverse_lazy("filme_list")