from fastapi import FastAPI
import joblib, pandas as pd, os
app = FastAPI()
MODEL_DIR = os.path.join(os.path.dirname(__file__), '..', 'models')
try:
    clf = joblib.load(os.path.join(MODEL_DIR, 'anomaly.joblib'))
except Exception:
    clf = None
try:
    predictor = joblib.load(os.path.join(MODEL_DIR, 'predictor.joblib'))
except Exception:
    predictor = None

@app.get('/anomaly')
def anomaly(q: float = 0.0):
    # simple health check / simulate anomaly scoring
    if clf is None:
        return {'status':'no-model'}
    import numpy as np
    score = float(clf.decision_function([[q]]))
    return {'score': score, 'is_anomaly': score < -0.1}

@app.get('/predict')
def predict():
    if predictor is None:
        return {'status':'no-model'}
    return {'prediction': predictor.get('last_ma')}
