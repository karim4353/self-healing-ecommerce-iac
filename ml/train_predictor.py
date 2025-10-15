# Very small predictor using moving average
import pandas as pd, argparse
parser = argparse.ArgumentParser()
parser.add_argument('--data', default='examples/sample_metrics.csv')
parser.add_argument('--out', default='ml/models/predictor.joblib')
args = parser.parse_args()

df = pd.read_csv(args.data)
df['ma'] = df['requests'].rolling(5,min_periods=1).mean()
pred = df['ma'].iloc[-1]
import joblib, os
os.makedirs('ml/models', exist_ok=True)
joblib.dump({'last_ma': float(pred)}, args.out)
print('Saved predictor to', args.out)
