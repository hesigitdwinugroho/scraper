import requests
from utils.api_client import post_publication

def get_scopus_publications(scopus_id, api_key, dosen_id=None, sumber='Scopus'):
    """
    Ambil publikasi dari Scopus API dan kirim ke API Laravel.
    Args:
        scopus_id (str): Scopus Author ID
        api_key (str): Scopus API Key
        dosen_id (int, optional): ID dosen untuk API
        sumber (str): Sumber publikasi
    Returns:
        list: List dict publikasi
    """
    url = f'https://api.elsevier.com/content/search/scopus'
    params = {
        'query': f'AU-ID({scopus_id})',
        'apiKey': api_key,
        'httpAccept': 'application/json',
        'count': 25
    }
    resp = requests.get(url, params=params)
    results = []
    if resp.status_code == 200:
        data = resp.json()
        entries = data.get('search-results', {}).get('entry', [])
        for entry in entries:
            pub = {
                'judul': entry.get('dc:title'),
                'tahun': int(entry.get('prism:coverDate', '')[:4]) if entry.get('prism:coverDate') else None,
                'jurnal': entry.get('prism:publicationName', ''),
                'penerbit': entry.get('dc:publisher', ''),
                'doi': entry.get('prism:doi', None),
                'url': entry.get('prism:url', ''),
                'dosen_id': dosen_id,
                'sumber': sumber
            }
            results.append(pub)
            post_publication(pub)
    return results
