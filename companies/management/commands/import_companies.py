from django.core.management.base import BaseCommand
from companies.models import Company, Building, NafCode
import requests



class Command(BaseCommand):
    help = 'Import companies and buildings from API'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--api-url',
            type=str,
            help='API URL to fetch data from',
            default="https://recherche-entreprises.api.gouv.fr/search?code_postal=69000,69001,69002,69003,69004,69006,69007,69008&etat_administratif=A&activite_principale=62.01Z,62.02A,62.02B,62.03Z,62.09Z,63.11Z,63.12Z,61.10Z,61.20Z,61.30Z,61.90Z,58.21Z,58.29A,58.29B,58.29C,95.11Z,46.51Z,47.41Z,64.11Z,64.19Z,64.20Z,65.11Z,65.12Z,26.11Z,26.12Z,26.20Z,26.30Z,70.22Z,71.12B,72.19Z,52.10B&tranche_effectif_salarie=11&per_page=25&page="
        )
        
    def handle(self, *args, **options):
        api_url = options['api_url']
        # &page=1&per_page=25
        continue_requests = True
        
        companies_created = 0
        companies_updated = 0
        buildings_created = 0
        
        for i in range(400):
            response = requests.get(api_url + i)
            response.raise_for_status()
            data = response.json()
            if len(data["results"]) == 0:
                break
            
            for company in data["results"]:
                if Company.objects.filter(siren = company["siren"]).exists() is False:
                    try:
                        effectif = int(company["tranche_effectif_salarie"])
                    except:
                        effectif = 0
                    
                    # Create company 
                    Company.objects.create(
                        siren = company["siren"],
                        raison_sociale = company["nom_raison_sociale"],
                        effectif = effectif,
                        naf_code = company["activite_principale"]
                    )
                    companies_created += 1
                
                for building in company["matching_etablissements"]:
                    # skip if building does no exist anymore
                    if building["etat_administratif"] != "A":
                        continue
                    