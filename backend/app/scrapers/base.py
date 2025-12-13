from datetime import datetime

class BaseScraper:
    """Interfaz simple para scrapers.

    Implementaciones deben proporcionar `search(model: str) -> list[dict]`.
    Cada dict debe tener: title, price, url, model_name, scraped_at.
    """

    site_name = "base"

    def search(self, model: str):
        raise NotImplementedError()

    @staticmethod
    def now():
        return datetime.utcnow()
