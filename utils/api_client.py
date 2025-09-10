import requests

def post_publication(data):
    """
    Kirim data publikasi ke endpoint Laravel.
    Args:
        data (dict): Payload publikasi
    Returns:
        dict: status response dari API
    """
    url = 'http://localhost:8000/api/scraper/publikasi'
    headers = {'X-PROGRES-UMS-KEY': 'progresums_secret_2025'}
    try:
        response = requests.post(url, json=data, headers=headers)
        return {
            'status_code': response.status_code,
            'success': response.ok,
            'data': response.json() if response.content else None
        }
    except Exception as e:
        return {
            'status_code': None,
            'success': False,
            'error': str(e)
        }
