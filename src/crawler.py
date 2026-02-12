import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from .config import HEADERS

"""
def get_soup(url):
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")

"""
def get_soup(url):
    response = requests.get(url, headers=HEADERS)
    print(response.text[:1000])  # imprime los primeros 1000 caracteres
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def extract_links(url, filter_keyword=None):
    soup = get_soup(url)
    links = []

    for a in soup.find_all("a", href=True):
        href = a["href"]
        full_url = urljoin(url, href)

        if filter_keyword:
            if filter_keyword in href:
                links.append(full_url)
        else:
            links.append(full_url)

    return list(set(links))
