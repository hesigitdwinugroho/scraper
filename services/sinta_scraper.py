import requests
from bs4 import BeautifulSoup
from utils.api_client import post_publication

def get_sinta_publications(sinta_id, dosen_id=None, sumber='Sinta'):
    """
    Scrap publikasi dari profil Sinta dan kirim ke API Laravel.
    Args:
        sinta_id (str): Sinta ID
        dosen_id (int, optional): ID dosen untuk API
        sumber (str): Sumber publikasi
    Returns:
        list: List dict publikasi
    """
    url = f'https://sinta.kemdikbud.go.id/authors/detail?id={sinta_id}&view=pub'
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, 'html.parser')
    results = []
    table = soup.find('table', {'id': 'pubs'})
    if not table:
        return results
    for row in table.find('tbody').find_all('tr'):
        cols = row.find_all('td')
        if len(cols) < 5:
            continue
        data = {
            'judul': cols[1].get_text(strip=True),
            'tahun': int(cols[2].get_text(strip=True)) if cols[2].get_text(strip=True).isdigit() else None,
            'jurnal': cols[3].get_text(strip=True),
            'url': cols[4].find('a')['href'] if cols[4].find('a') else '',
            'dosen_id': dosen_id,
            'sumber': sumber,
            'penerbit': '',
            'doi': None
        }
        results.append(data)
        post_publication(data)
    return results
