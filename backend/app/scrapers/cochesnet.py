import requests
from bs4 import BeautifulSoup
from .base import BaseScraper


class CochesNetScraper(BaseScraper):
    site_name = "cochesnet"

    def search(self, model: str):
        items = []
        try:
            q = model.replace(' ', '+')
            url = f"https://www.coches.net/segunda-mano/?q={q}"
            resp = requests.get(url, timeout=10, headers={"User-Agent": "carcompare-bot/1.0"})
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')

            # intenta varias selectores comunes; ajustar según cambios en la web
            ads = soup.select('article') or soup.select('.listing') or soup.select('.ad')
            for a in ads[:12]:
                title = a.select_one('h2') or a.select_one('.Title') or a.select_one('.listing-title')
                price = a.select_one('.price') or a.select_one('.ListingPrice')
                link = a.select_one('a')
                try:
                    p_text = price.get_text(strip=True) if price else ''
                    p = float(p_text.replace('€', '').replace('.', '').split()[0]) if p_text else 0.0
                except Exception:
                    p = 0.0

                items.append({
                    'title': title.get_text(strip=True) if title else a.get_text(strip=True)[:80],
                    'price': p,
                    'url': link['href'] if link and link.has_attr('href') else url,
                    'model_name': model,
                    'scraped_at': self.now(),
                })
        except Exception:
            return []

        return items
