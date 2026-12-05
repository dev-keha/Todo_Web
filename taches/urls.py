from django.urls import path

from . import views

app_name = 'taches'

urlpatterns = [
    path('', views.liste_taches, name='liste'),
    path('categorie/<int:category_id>/', views.liste_taches, name='par_categorie'),
    path('tache/<int:pk>/', views.detail_tache, name='detail'),
]