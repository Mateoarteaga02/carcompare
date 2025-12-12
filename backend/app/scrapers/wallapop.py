from .base import BaseScraper
from playwright.sync_api import sync_playwright


class WallapopScraper(BaseScraper):
    site_name = 'wallapop'

    def search(self, model: str):
        items = []
        query = model.replace(' ', '+')
        url = f'https://es.wallapop.com/search?search_text={query}'

        try:
            print(f"wallapop: launching browser for query={model}")
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu", "--single-process"])
                page = browser.new_page()
                page.set_default_navigation_timeout(30000)
                page.goto(url, timeout=20000, wait_until='networkidle')
                # wait for results to render
                page.wait_for_selector('article', timeout=15000)
                articles = page.query_selector_all('article')
                for a in articles[:15]:
                    try:
                        title_el = a.query_selector('h3') or a.query_selector('a')
                        price_el = a.query_selector('[data-testid="price"]') or a.query_selector('.ItemCard-price')
                        link_el = a.query_selector('a')
                        title = title_el.inner_text().strip() if title_el else a.inner_text()[:80]
                        price_text = price_el.inner_text().strip() if price_el else ''
                        # extract numbers
                        p_val = 0.0
                        try:
                            p_val = float(''.join(ch for ch in price_text if (ch.isdigit() or ch=='.' or ch==',' )).replace(',', '.'))
                        except Exception:
                            p_val = 0.0
                        link = link_el.get_attribute('href') if link_el else url
                        if link and link.startswith('/'):
                            link = 'https://es.wallapop.com' + link

                        items.append({
                            'title': title,
                            'price': p_val,
                            'url': link,
                            'model_name': model,
                            'scraped_at': self.now(),
                        })
                    except Exception:
                        continue
                browser.close()
                print(f"wallapop: scraped {len(items)} items for query={model}")
        except Exception:
            return []

        return items
from .base import BaseScraper
from playwright.sync_api import sync_playwright


class WallapopScraper(BaseScraper):
    site_name = 'wallapop'

    def _parse_price(self, text: str) -> float:
        try:
            t = text.replace('€', '').replace('.', '').replace(',', '.').strip()
            parts = t.split()
            return float(parts[0])
        except Exception:
            return 0.0

    def search(self, model: str):
        items = []
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                q = model.replace(' ', '%20')
                url = f'https://es.wallapop.com/search?keywords={q}'
                page.goto(url, timeout=30000)
                page.wait_for_selector('article', timeout=10000)
                cards = page.query_selector_all('article')
                for c in cards[:12]:
                    try:
                        title_el = c.query_selector('h2') or c.query_selector('a')
                        title = title_el.inner_text().strip() if title_el else 'Sin título'
                        price_el = c.query_selector('[aria-label^="Precio"]') or c.query_selector('.price')
                        price_text = price_el.inner_text().strip() if price_el else ''
                        link_el = c.query_selector('a')
                        href = link_el.get_attribute('href') if link_el else url
                        if href and href.startswith('/'):
                            href = 'https://es.wallapop.com' + href
                        items.append({
                            'title': title,
                            'price': self._parse_price(price_text),
                            'url': href,
                            'model_name': model,
                            'scraped_at': self.now(),
                        })
                    except Exception:
                        continue
                browser.close()
        except Exception:
            return []

        return items
