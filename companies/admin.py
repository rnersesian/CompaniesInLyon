from django.contrib import admin
from .models import NafCode, Building, Company

@admin.register(NafCode)
class NafCodeAdmin(admin.ModelAdmin):
    list_display = ['naf_code', 'label']
    search_fields = ['naf_code', 'label']
    
@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ["raison_sociale", "siren", "effectif"]
    search_fields = ["raison_sociale", "siren", "effectif"]
    
@admin.register(Building)
class BuildingAdmin(admin.ModelAdmin):
    list_display = ["siret","company","company_raison_sociale","effectif", "company__naf_code__label"]
    search_fields = ["siret","company__raison_sociale","effectif"]

    def company_raison_sociale(self, obj):
        return obj.company.raison_sociale if obj.company else "-"
    company_raison_sociale.short_description = "Raison sociale"
    