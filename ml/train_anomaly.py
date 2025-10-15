import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--data', default='examples/sample_metrics.csv')
parser.add_argument('--out', default='ml/models/anomaly.joblib')
args = parser.parse_args()

df = pd.read_csv(args.data)
X = df[['requests']].values
clf = IsolationForest(contamination=0.01, random_state=42)
clf.fit(X)
import os
os.makedirs('ml/models', exist_ok=True)
joblib.dump(clf, args.out)
print('Saved anomaly model to', args.out)
