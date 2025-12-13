import uuid
import datetime

from app import tasks, database, crud


def test_run_scrapers_creates_ads(monkeypatch):
    class DummyScraper:
        def search(self, model):
            return [{
                'title': 'Integration Test Car',
                'price': 999.0,
                'url': 'https://example.test/car/1',
                'model_name': model,
                'scraped_at': datetime.datetime.utcnow(),
            }]

    # Patch the get_scrapers used by tasks to return our dummy scraper
    monkeypatch.setattr(tasks, 'get_scrapers', lambda sites=None: [DummyScraper()])

    model = f"integration-{uuid.uuid4().hex[:8]}"
    saved_ids = tasks.run_scrapers(model, sites=['dummy'])
    assert isinstance(saved_ids, list)
    assert len(saved_ids) >= 1

    db = database.SessionLocal()
    try:
        ad = crud.get_best_ad_by_model(db, model)
        assert ad is not None
        assert ad.title == 'Integration Test Car'
    finally:
        db.close()
