from django.db import models

class Ecole(models.Model):
    nom = models.CharField(max_length=200)
    latitude = models.FloatField()
    longitude = models.FloatField()
    est_bureau_inspection = models.BooleanField(default=False) # Pour marquer le point V0

    def __str__(self):
        return self.nom
