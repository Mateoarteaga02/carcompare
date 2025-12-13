import requests
from bs4 import BeautifulSoup
from .base import BaseScraper


class Autoscout24Scraper(BaseScraper):
    site_name = "autoscout24"

    def search(self, model: str):
        items = []
        try:
            q = model.replace(' ', '+')
            url = f"https://www.autoscout24.com/lst?sort=standard&cy=ES&searchId=1&makeModelVariant1.modelName={q}"
            resp = requests.get(url, timeout=10, headers={"User-Agent": "carcompare-bot/1.0"})
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')
            ads = soup.select('.cl-list-element') or soup.select('.ListItem')
            for a in ads[:10]:
                title = a.select_one('.cldt-summary-title') or a.select_one('.Title')
                price = a.select_one('.cldt-price') or a.select_one('.Price')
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
            return []

        return items
