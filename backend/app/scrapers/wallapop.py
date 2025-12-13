from .base import BaseScraper
from playwright.sync_api import sync_playwright


class WallapopScraper(BaseScraper):
    site_name = 'wallapop'

    def search(self, model: str):
        items = []
        query = model.replace(' ', '+')
        url = f'https://es.wallapop.com/search?search_text={query}'
from time import sleep
from .base import BaseScraper
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout


class WallapopScraper(BaseScraper):
    site_name = 'wallapop'
    RETRIES = 3
    RETRY_DELAY = 2

    def _parse_price(self, text: str) -> float:
        try:
            t = text.replace('€', '').replace('.', '').replace(',', '.').strip()
            parts = t.split()
            return float(parts[0])
        except Exception:
            return 0.0

    def search(self, model: str):
        items = []
        q = model.replace(' ', '%20')
        url = f'https://es.wallapop.com/search?keywords={q}'

        last_exc = None
        for attempt in range(1, self.RETRIES + 1):
            try:
                with sync_playwright() as p:
                    browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu", "--single-process"])
                    page = browser.new_page()
                    page.set_default_navigation_timeout(30000)
                    page.goto(url, timeout=25000, wait_until='networkidle')
                    page.wait_for_selector('article', timeout=15000)
                    cards = page.query_selector_all('article')
                    for c in cards[:15]:
                        try:
                            title_el = c.query_selector('h2') or c.query_selector('h3') or c.query_selector('a')
                            title = title_el.inner_text().strip() if title_el else 'Sin título'
                            price_el = c.query_selector('[aria-label^="Precio"]') or c.query_selector('[data-testid="price"]') or c.query_selector('.price')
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
                    try:
                        browser.close()
                    except Exception:
                        pass
                    if items:
                        return items
                    # if no items, try again
            except (PlaywrightTimeout, Exception) as e:
                last_exc = e
                try:
                    browser.close()
                except Exception:
                    pass
                if attempt < self.RETRIES:
                    sleep(self.RETRY_DELAY)
                    continue
                else:
                    return []

        # fallback
        return []
