from typing import List, Dict
from .base import BaseScraper
import requests
from bs4 import BeautifulSoup


class VenderCarAnunciosScraper(BaseScraper):
    site_name = 'vendercaranuncios'

    def search(self, model: str) -> List[Dict]:
        try:
            q = model.replace(' ', '+')
            url = f'https://www.vendercaranuncios.com/buscar/?q={q}'
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')
            results = []
            for el in soup.select('.ad-card, article, .offer')[:30]:
                title_el = el.select_one('h2, h3, .title')
                link_el = el.select_one('a')
                price_el = el.select_one('.price, .precio')
                title = title_el.get_text(strip=True) if title_el else None
                href = link_el.get('href') if link_el else None
                price = price_el.get_text(strip=True) if price_el else None
                results.append({'title': title, 'price': price, 'url': href, 'model_name': model})
            return results
        except Exception:
            return []
