from .milanuncios import MilanunciosScraper
from .autoscout24 import Autoscout24Scraper
from .cochesnet import CochesNetScraper
from .stubs import (
    WallapopScraper as StubWallapop,
    CochesComScraper,
    VenderCarAnunciosScraper,
    UnAnuncioScraper,
    CochesDeOcasionScraper,
    ElParkingScraper,
    AnunciosScraper,
    SegundamanoProScraper,
)
from .wallapop import WallapopScraper
from .autoocasion import AutoocasionScraper
from .trovit import TrovitScraper
from .cochescom import CochesComScraper
from .vendercaranuncios import VenderCarAnunciosScraper
from .unanuncio import UnAnuncioScraper
from .cochesdeocasion import CochesDeOcasionScraper
from .elparking import ElParkingScraper
from .anuncios import AnunciosScraper
from .segundamano_pro import SegundamanoProScraper

AVAILABLE_SITES = {
    'milanuncios': MilanunciosScraper,
    'autoscout24': Autoscout24Scraper,
    'cochesnet': CochesNetScraper,
    'wallapop': WallapopScraper,
    'autoocasion': AutoocasionScraper,
    'trovit': TrovitScraper,
    'cochescom': CochesComScraper,
    'vendercaranuncios': VenderCarAnunciosScraper,
    'unanuncio': UnAnuncioScraper,
    'cochesdeocasion': CochesDeOcasionScraper,
    'cochescom': CochesComScraper,
    'vendercaranuncios': VenderCarAnunciosScraper,
    'unanuncio': UnAnuncioScraper,
    'cochesdeocasion': CochesDeOcasionScraper,
    'elparking': ElParkingScraper,
    'anuncios': AnunciosScraper,
    'segundamano_pro': SegundamanoProScraper,
}


def get_scrapers(names=None):
    """Devuelve instancias de scrapers. Si `names` es None devuelve todos."""
    if names:
        out = []
        for n in names:
            key = n.strip().lower().replace(' ', '').replace('.', '').replace('-', '').replace('_', '')
            # try direct
            cls = AVAILABLE_SITES.get(n.strip().lower()) or AVAILABLE_SITES.get(key)
            if cls:
                out.append(cls())
        return out

    return [cls() for cls in AVAILABLE_SITES.values()]
