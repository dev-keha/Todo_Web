from django.contrib import admin

from taches.models import Tache, Categorie


# Register your models here.

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom']
    search_fields = ['nom']



@admin.register(Tache)
class TacheAdmin(admin.ModelAdmin):
    list_display = ["titre", "categorie", "priorite", "echeance", 'terminee']
    list_filter = ['categorie', 'priorite', 'terminee']
    search_fields = ['titre', "description"]