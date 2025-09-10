import requests
from utils.api_client import post_publication

def get_crossref_publications(author_name, dosen_id=None, sumber='Crossref'):
    """
    Ambil publikasi dari Crossref API dan kirim ke API Laravel.
    Args:
        author_name (str): Nama penulis
        dosen_id (int, optional): ID dosen untuk API
        sumber (str): Sumber publikasi
    Returns:
        list: List dict publikasi
    """
    url = 'https://api.crossref.org/works'
    params = {
        'query.author': author_name,
        'rows': 25
    }
    resp = requests.get(url, params=params)
    results = []
    if resp.status_code == 200:
        items = resp.json().get('message', {}).get('items', [])
        for item in items:
            pub = {
                'judul': item.get('title', [''])[0] if item.get('title') else '',
                'tahun': item.get('issued', {}).get('date-parts', [[None]])[0][0],
                'jurnal': item.get('container-title', [''])[0] if item.get('container-title') else '',
                'doi': item.get('DOI', None),
                'url': item.get('URL', ''),
                'dosen_id': dosen_id,
                'sumber': sumber,
                'penerbit': item.get('publisher', '')
            }
            results.append(pub)
            post_publication(pub)
    return results
