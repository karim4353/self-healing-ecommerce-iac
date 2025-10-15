import pandas as pd, numpy as np, os
t = pd.date_range(end=pd.Timestamp.now(), periods=200, freq='T')
values = 50 + 5*np.sin(np.linspace(0,10,200)) + np.random.normal(0,1,200)
df = pd.DataFrame({'ts': t, 'requests': values})
os.makedirs('examples', exist_ok=True)
df.to_csv('examples/sample_metrics.csv', index=False)
print('Wrote examples/sample_metrics.csv')