import os
from redis import Redis
from rq import Queue
from .scrapers import get_scrapers
from . import crud, database
from .schemas import AdCreate


def run_scrapers(model: str, sites=None):
    """Run scrapers synchronously (called by RQ worker).

    Returns list of created ad ids.
    """
    db = database.SessionLocal()
    try:
        scrapers = get_scrapers(sites)
        saved_ids = []
        for s in scrapers:
            items = s.search(model)
            for it in items:
                if 'model_name' not in it:
                    it['model_name'] = model
                if 'scraped_at' not in it:
                    from datetime import datetime
                    it['scraped_at'] = datetime.utcnow()
                try:
                    db_ad = crud.create_ad(db, AdCreate(**it))
                    saved_ids.append(db_ad.id)
                except Exception:
                    continue
        return saved_ids
    finally:
        db.close()


def enqueue_scrape(model: str, sites=None, redis_url: str | None = None):
    redis_url = redis_url or os.environ.get('REDIS_URL', 'redis://redis:6379')
    conn = Redis.from_url(redis_url)
    q = Queue('default', connection=conn)
    job = q.enqueue(run_scrapers, model, sites)
    return job.get_id()
