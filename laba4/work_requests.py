def get_website_status(url):
    import requests
    response = requests.get(url)
    return f"Сайт {url} відповів із кодом {response.status_code}"