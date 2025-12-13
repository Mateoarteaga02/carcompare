from fastapi import FastAPI, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session
from . import models, schemas, crud, database
from .config import settings
from datetime import datetime
from .scrapers import get_scrapers, AVAILABLE_SITES
from .auth import generate_api_key, get_current_user
from .tasks import enqueue_scrape
from redis import Redis
from rq.job import Job
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware



app = FastAPI(title="CarCompare API")

# Rate limiting (per remote IP)
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)


@app.on_event("startup")
def startup():
    database.create_tables()


@app.get("/search")
@limiter.limit("10/minute")
def search(request: Request, model: str, sites: str | None = Query(None, description="Comma-separated site keys"), db: Session = Depends(database.get_db), current_user: models.User = Depends(get_current_user)):
    """Encola la tarea de scraping y devuelve un `job_id` para consultarlo.

    Frontend debe consultar `/jobs/{job_id}` para el estado/resultados.
    """
    if not model:
        raise HTTPException(status_code=400, detail="model query parameter required")

    site_list = [s.strip().lower() for s in sites.split(",")] if sites else None
    job_id = enqueue_scrape(model, site_list)
    return {"job_id": job_id}



@app.get("/jobs/{job_id}")
def job_status(job_id: str):
    redis_url = "redis://redis:6379"
    conn = Redis.from_url(redis_url)
    try:
        job = Job.fetch(job_id, connection=conn)
    except Exception:
        raise HTTPException(status_code=404, detail="Job not found")

    status = job.get_status()
    result = job.result if job.is_finished else None
    return {"id": job_id, "status": status, "result": result}



@app.post("/users", response_model=schemas.UserWithKey)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    key = generate_api_key()
    db_user = crud.create_user(db, user.username, key)
    return {"id": db_user.id, "username": db_user.username, "api_key": db_user.api_key}



@app.get("/health")
def health():
    return {"status": "ok"}
