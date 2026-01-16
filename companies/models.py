from django.db import models


class NafCode(models.Model):
    naf_code = models.CharField(max_length=10, unique=True)
    label = models.CharField(max_length=255, blank=False)

    def __str__(self):
        return f"{self.naf_code} - {self.label}"

    class Meta:
        verbose_name = "NAF Code"
        verbose_name_plural = "NAF Codes"
        ordering = ['naf_code']


class Company(models.Model):
    siren = models.CharField(max_length=255, unique=True, blank=False)
    raison_sociale = models.CharField(max_length=255, blank=False)
    effectif = models.IntegerField(blank=True, default=0)
    naf_code = models.ForeignKey(NafCode, on_delete=models.PROTECT, related_name="companies", blank=True, null=True)

    def __str__(self):
        return f"{self.siren} - {self.raison_sociale}"

    class Meta:
        verbose_name = "Company"
        verbose_name_plural = "Companies"
        ordering = ['raison_sociale']


class Building(models.Model):
    siret = models.CharField(max_length=255, default=None)
    code_postal = models.CharField(max_length=10, blank=False)
    ville = models.CharField(max_length=255, blank=False)
    adresse = models.CharField(max_length=255, blank=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="buildings")
    effectif = models.IntegerField(blank=True, default=0)

    def __str__(self):
        return f"{self.adresse}, {self.code_postal} {self.ville}"

    class Meta:
        verbose_name = "Building"
        verbose_name_plural = "Buildings"
        ordering = ['ville', 'code_postal']

