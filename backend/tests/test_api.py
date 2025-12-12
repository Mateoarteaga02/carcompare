import pytest
from fastapi.testclient import TestClient
import uuid

from app.main import app


@pytest.fixture
def client():
    return TestClient(app)


def test_create_user_and_search(monkeypatch, client):
    # create user with unique name to avoid conflicts in CI
    uname = f"ci_user_{uuid.uuid4().hex[:8]}"
    resp = client.post('/users', json={'username': uname})
    assert resp.status_code == 200
    data = resp.json()
    assert 'api_key' in data
    api_key = data['api_key']

    # patch enqueue_scrape to avoid external services and return fake job id
    monkeypatch.setattr('app.main.enqueue_scrape', lambda model, sites=None: 'fake-job-1')

    resp2 = client.get('/search?model=Corolla', headers={'X-API-Key': api_key})
    assert resp2.status_code == 200
    j = resp2.json()
    assert j.get('job_id') == 'fake-job-1'
