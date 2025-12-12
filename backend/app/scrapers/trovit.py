from typing import List, Dict
from .base import BaseScraper
import requests
from bs4 import BeautifulSoup


class TrovitScraper(BaseScraper):
    site_name = 'trovit'

    def search(self, model: str) -> List[Dict]:
        """Búsqueda básica en Trovit — implementación tolerante a fallos.

        Devuelve lista vacía si no puede parsear la página.
        """
        try:
            q = model.replace(' ', '%20')
            url = f'https://coches.trovit.es/resultado?q={q}'
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')
            results = []
            for item in soup.select('.resItem, .item, article')[:30]:
                title_el = item.select_one('.title, a, h2, h3')
                link_el = item.select_one('a')
                price_el = item.select_one('.price, .precio')
                title = title_el.get_text(strip=True) if title_el else None
                href = link_el.get('href') if link_el else None
                price = price_el.get_text(strip=True) if price_el else None
                results.append({'title': title, 'price': price, 'url': href, 'model_name': model})
            return results
        except Exception:
            return []
