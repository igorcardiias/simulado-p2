from django.urls import path
from .views import FilmeListView, FilmeCreateView

urlpatterns = [
    path("", FilmeListView.as_view(), name="filme_list"),
    path("create", FilmeCreateView.as_view(), name="filme_create")
]