import os
from pathlib import Path
import requests

import pytest


def _load_fixture(name):
    p = Path(__file__).parent / 'fixtures' / name
    return p.read_text(encoding='utf-8')


class DummyResp:
    def __init__(self, text):
        self.text = text
        self.status_code = 200

    def raise_for_status(self):
        return None


@pytest.mark.parametrize('scraper_name,fixture', [
    ('cochescom', 'cochescom.html'),
    ('vendercaranuncios', 'vendercaranuncios.html'),
    ('unanuncio', 'unanuncio.html'),
    ('cochesdeocasion', 'cochesdeocasion.html'),
    ('elparking', 'elparking.html'),
    ('anuncios', 'anuncios.html'),
    ('segundamano_pro', 'segundamano_pro.html'),
])
def test_scraper_parses_fixture(monkeypatch, scraper_name, fixture):
    from app.scrapers.factory import get_scrapers

    html = _load_fixture(fixture)

    def fake_get(url, timeout=10):
        return DummyResp(html)

    monkeypatch.setattr(requests, 'get', fake_get)

    scrapers = get_scrapers([scraper_name])
    assert len(scrapers) == 1
    res = scrapers[0].search('Corolla')
    assert isinstance(res, list)
    assert len(res) >= 1
    first = res[0]
    assert 'title' in first and first['title'] is not None
    assert 'url' in first
