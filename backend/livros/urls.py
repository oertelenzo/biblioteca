from django.urls import path

from . import views

urlpatterns = [
    path("livros/", views.livro_lista),
    path("livros/<int:id>/", views.livro_detalhe),
]
