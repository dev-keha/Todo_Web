from django.db import models

# Create your models here.

class Categorie(models.Model):
    nom = models.CharField("nom", max_length=100, unique=True)

    def __str__(self):
        return self.nom

class Tache(models.Model):
    class Priorite(models.TextChoices):
        BASSE = "basse", "Basse"
        MOYENNE = "moyenne", "Moyenne"
        Hauteur = "hauteur", "Hauteur"
    titre = models.CharField("titre", max_length=200)
    description= models.TextField("description", blank=True)
    priorite = models.CharField("priorité", max_length=10, choices=Priorite.choices, default=Priorite.MOYENNE)
    echeance = models.DateField("échéance", blank=True, null=True)
    terminee = models.BooleanField("terminée", default=False)
    date_creation = models.DateTimeField("date de création", auto_now_add=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name="categorie", verbose_name="catégorie")

    def __str__(self):
        return self.titre
