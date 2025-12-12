import requests
from bs4 import BeautifulSoup
from .base import BaseScraper


class MilanunciosScraper(BaseScraper):
    site_name = "milanuncios"

    def search(self, model: str):
        """Intento de scraping sencillo; puede fallar si la web cambia o bloquea.

        Devuelve lista de dicts con campos esperados.
        """
        items = []
        try:
            q = model.replace(' ', '+')
            url = f"https://www.milanuncios.com/coches-de-segunda-mano/?q={q}"
            resp = requests.get(url, timeout=10, headers={"User-Agent": "carcompare-bot/1.0"})
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')
            ads = soup.select('.ad-item') or soup.select('.ad')
            for a in ads[:10]:
                title = a.select_one('.ad-title')
                price = a.select_one('.ad-price')
                link = a.select_one('a')
                try:
                    p = float(price.get_text(strip=True).replace('€', '').replace('.', '').split()[0])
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
            # En caso de error devolvemos vacío; el sistema puede usar mocks
            return []

        return items
