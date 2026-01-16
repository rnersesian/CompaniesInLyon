import csv
import os
import sys
import django

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from companies.models import Company, Building, NafCode



curr_dir = os.path.dirname(os.path.abspath(__file__))
naf_codes = {}

with open(os.path.join(curr_dir, "data/naf_codes.csv"), "r", encoding="utf-8") as file:
    csvFile = csv.DictReader(file, delimiter="|")
    naf_codes = {row["naf_code"]: row["label"] for row in csvFile}
    
    if naf_codes == {}:
        exit()
    
    unkown_codes = NafCode.objects.filter(label = "Unknown")
    for code in unkown_codes:
        print(naf_codes.get("4110B"))
        NafCode.objects.filter(naf_code = code.naf_code).update(label = naf_codes.get(code.naf_code.replace('.', '')) or "Unknown")



