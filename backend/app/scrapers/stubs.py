"""Stubs para scrapers no implementados todavía.

Cada clase devuelve lista vacía y tiene un comentario TODO para implementar.
"""
from .base import BaseScraper


class WallapopScraper(BaseScraper):
    site_name = 'wallapop'

    def search(self, model: str):
        # TODO: Implementar scraping (probablemente requiere JS/Playwright)
        return []


class AutoocasionScraper(BaseScraper):
    site_name = 'autoocasion'

    def search(self, model: str):
        # TODO: Implementar
        return []


class TrovitScraper(BaseScraper):
    site_name = 'trovit'

    def search(self, model: str):
        # TODO: Implementar
        return []


class CochesComScraper(BaseScraper):
    site_name = 'cochescom'

    def search(self, model: str):
        # TODO: Implementar
        return []


class VenderCarAnunciosScraper(BaseScraper):
    site_name = 'vendercaranuncios'

    def search(self, model: str):
        # TODO: Implementar
        return []


class UnAnuncioScraper(BaseScraper):
    site_name = 'unanuncio'

    def search(self, model: str):
        # TODO: Implementar
        return []


class CochesDeOcasionScraper(BaseScraper):
    site_name = 'cochesdeocasion'

    def search(self, model: str):
        # TODO: Implementar
        return []


class ElParkingScraper(BaseScraper):
    site_name = 'el_parking'

    def search(self, model: str):
        # TODO: Implementar
        return []


class AnunciosScraper(BaseScraper):
    site_name = 'anuncios'

    def search(self, model: str):
        # TODO: Implementar
        return []


class SegundamanoProScraper(BaseScraper):
    site_name = 'segundamano_pro'

    def search(self, model: str):
        # TODO: Implementar
        return []
