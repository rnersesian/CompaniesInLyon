import os
import sys
import django
import time

# Add the project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from companies.models import Company, Building, NafCode
import requests

base_url = "https://recherche-entreprises.api.gouv.fr/search?code_postal=69000,69001,69002,69003,69004,69006,69007,69008,69600,69001&etat_administratif=A&tranche_effectif_salarie=11&per_page=25&page="

continue_requests = True
        
companies_created = 0
buildings_created = 0

for i in range(1, 400):
    response = requests.get(base_url + str(i))
    response.raise_for_status()
    data = response.json()
    if len(data["results"]) == 0:
        break
    
    for company in data["results"]:
        
        if NafCode.objects.filter(naf_code = company["activite_principale"]).exists() is False:
            NafCode.objects.create(
                naf_code = company["activite_principale"],
                label = "Unkown"
            )
        
        if Company.objects.filter(siren = company["siren"]).exists() is False:
            try:
                effectif = int(company["tranche_effectif_salarie"])
            except:
                effectif = 0
                
            naf_code_str = company.get("activite_principale")
            naf_code_obj = None
            if naf_code_str:
                try:
                    naf_code_obj = NafCode.objects.get(naf_code=naf_code_str)
                except NafCode.DoesNotExist:
                    print(f"NAF Code {naf_code_str} not found for SIREN {company['siren']}")
                        
            # Create company 
            Company.objects.create(
                siren = company["siren"],
                raison_sociale = company["nom_raison_sociale"] or company["nom_complet"],
                effectif = effectif,
                naf_code = naf_code_obj
            )
            companies_created += 1
        current_company = Company.objects.filter(siren=company["siren"]).first()
        
        for building in company["matching_etablissements"]:
            # skip if building does no exist anymore OR is already created
            if building["etat_administratif"] != "A":
                continue
            if Building.objects.filter(siret = building["siret"]).exists():
                continue
            
            try:
                effectif = int(building["tranche_effectif_salarie"])
            except:
                effectif = 0
            
            Building.objects.create(
                siret = building["siret"],
                code_postal = building["code_postal"],
                ville = building["libelle_commune"],
                adresse = building["adresse"],
                latitude = building["latitude"],
                longitude = building["longitude"],
                company = current_company,
                effectif = effectif
            )
            buildings_created += 1
            
    time.sleep(0.5)

print(f"Company created : {companies_created}")
print(f"Building created : {buildings_created}")