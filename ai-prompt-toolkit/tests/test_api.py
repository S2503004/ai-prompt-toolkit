from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_eval_endpoint_success():
    resp = client.post('/v1/prompt/eval', json={'prompt':'Hello world','metadata':{}})
    assert resp.status_code == 200
    data = resp.json()
    assert 'score' in data and 'tokens' in data

def test_eval_endpoint_bad_request():
    resp = client.post('/v1/prompt/eval', json={'prompt':'','metadata':{}})
    assert resp.status_code == 400
