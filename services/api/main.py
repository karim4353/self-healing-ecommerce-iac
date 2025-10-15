from fastapi import FastAPI, HTTPException
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import random, time

app = FastAPI()
REQUESTS = Counter('api_requests_total', 'Total API requests')
ERRORS = Counter('api_errors_total', 'Total API errors')
LATENCY = Histogram('api_request_latency_seconds', 'Request latency')

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.get('/items')
def items(q: str = None):
    with LATENCY.time():
        REQUESTS.inc()
        # simulate variable latency
        delay = random.choice([0.05, 0.1, 0.2, 0.5, 1.5])
        time.sleep(delay)
        # occasionally produce errors
        if random.random() < 0.02:
            ERRORS.inc()
            raise HTTPException(status_code=500, detail='simulated error')
        return {'items': [{'id': 1, 'name': 'Widget'}], 'latency': delay}

@app.get('/metrics')
def metrics():
    resp = generate_latest()
    return Response(content=resp, media_type=CONTENT_TYPE_LATEST)
