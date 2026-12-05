from django.db.models import F
from django.shortcuts import render, get_object_or_404

from taches.models import Tache, Categorie


# Create your views here.


def liste_taches(request, category_id = None):
  taches = Tache.objects.select_related("categorie").order_by(F("echeance").asc(nulls_last=True), "titre")
  categorie = None

  if(category_id is not None):
      categorie = get_object_or_404(Categorie, pk=category_id)
      taches = taches.filter(categorie=categorie)

  return render(request, "taches/liste.html", {
      "taches": taches,
      "categories": Categorie.objects.all(),
      "categorie_active": categorie
  })

def detail_tache(request, pk):
    tache = get_object_or_404(Tache.objects.select_related("categorie"), pk=pk)

    return render(request, "taches/detail.html", {
      "tache": tache,
      "catgories": Categorie.objects.all(),
    })