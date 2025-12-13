from typing import List, Dict
from .base import BaseScraper
import requests
from bs4 import BeautifulSoup


class CochesComScraper(BaseScraper):
    site_name = 'cochescom'

    def search(self, model: str) -> List[Dict]:
        try:
            q = model.replace(' ', '+')
            url = f'https://www.coches.com/ocasion/?q={q}'
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')
            results = []
            for card in soup.select('.listing-item, .ad, article')[:30]:
                title_el = card.select_one('.listing-item-title, h2, h3, .title')
                link_el = card.select_one('a')
                price_el = card.select_one('.price, .listing-item-price')
                title = title_el.get_text(strip=True) if title_el else None
                href = link_el.get('href') if link_el else None
                price = price_el.get_text(strip=True) if price_el else None
                results.append({'title': title, 'price': price, 'url': href, 'model_name': model})
            return results
        except Exception:
            return []
