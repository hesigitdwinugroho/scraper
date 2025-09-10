import csv
import requests
from services.scopus_scraper import get_scopus_publications
from services.sinta_scraper import get_sinta_publications
from services.scholar_scraper import get_scholar_publications

def get_dosen_list(source='csv', path='dosen.csv', api_url=None):
    if source == 'csv':
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    elif source == 'api' and api_url:
        resp = requests.get(api_url)
        return resp.json()
    return []

def main():
    # Ganti source dan path/api_url sesuai kebutuhan
    dosen_list = get_dosen_list(source='csv', path='dosen.csv')
    for dosen in dosen_list:
        print(f"Sync: {dosen.get('nama')}")
        if dosen.get('scopus_id'):
            hasil = get_scopus_publications(dosen['scopus_id'], dosen.get('scopus_api_key', ''), dosen_id=dosen.get('id'))
            print(f"  Scopus: {len(hasil)} publikasi")
        if dosen.get('sinta_id'):
            hasil = get_sinta_publications(dosen['sinta_id'], dosen_id=dosen.get('id'))
            print(f"  Sinta: {len(hasil)} publikasi")
        if dosen.get('scholar_id'):
            hasil = get_scholar_publications(dosen['scholar_id'], dosen_id=dosen.get('id'))
            print(f"  Scholar: {len(hasil)} publikasi")

if __name__ == "__main__":
    main()
