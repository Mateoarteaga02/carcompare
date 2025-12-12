from typing import List, Dict
from .base import BaseScraper
import requests
from bs4 import BeautifulSoup


class AutoocasionScraper(BaseScraper):
    site_name = 'autoocasion'

    def search(self, model: str) -> List[Dict]:
        """Búsqueda básica en Autoocasion: intenta obtener títulos/urls.

        Nota: implementación simple y tolerante a fallos — devuelve lista vacía si no puede parsear.
        """
        try:
            q = model.replace(' ', '+')
            url = f'https://www.autoocasion.com/coches-segunda-mano/buscar/?q={q}'
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')
            results = []
            # Buscamos tarjetas de anuncio comunes
            for card in soup.select('article, .card, .offer')[:30]:
                title_el = card.select_one('h2, h3, .title')
                link_el = card.select_one('a')
                price_el = card.select_one('.price, .precio')
                title = title_el.get_text(strip=True) if title_el else None
                href = link_el.get('href') if link_el else None
                price = price_el.get_text(strip=True) if price_el else None
                results.append({'title': title, 'price': price, 'url': href, 'model_name': model})
            return results
        except Exception:
            return []
