def test_scraper_classes_exist():
    from app.scrapers.factory import AVAILABLE_SITES

    assert 'autoocasion' in AVAILABLE_SITES
    assert 'trovit' in AVAILABLE_SITES


def test_scrapers_expose_search_method():
    from app.scrapers.factory import get_scrapers

    scrapers = get_scrapers(['autoocasion', 'trovit'])
    for s in scrapers:
        assert hasattr(s, 'search')
        assert callable(getattr(s, 'search'))
