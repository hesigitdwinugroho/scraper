from scholarly import scholarly
from utils.api_client import post_publication

def get_scholar_publications(scholar_id, dosen_id=None, sumber='Google Scholar'):
    """
    Ambil publikasi dari Google Scholar dan kirim ke API Laravel.
    Args:
        scholar_id (str): Google Scholar ID
        dosen_id (int, optional): ID dosen untuk API
        sumber (str): Sumber publikasi
    Returns:
        list: List dict publikasi
    """
    author = scholarly.search_author_id(scholar_id)
    author = scholarly.fill(author, sections=['publications'])
    results = []
    for pub in author.get('publications', []):
        bib = pub.get('bib', {})
        data = {
            'judul': bib.get('title'),
            'tahun': int(bib.get('pub_year', 0)) if bib.get('pub_year') else None,
            'jurnal': bib.get('journal', ''),
            'url': pub.get('pub_url', ''),
            'dosen_id': dosen_id,
            'sumber': sumber,
            'penerbit': bib.get('publisher', ''),
            'doi': bib.get('doi', None)
        }
        results.append(data)
        post_publication(data)
    return results
