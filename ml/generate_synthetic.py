import numpy as np, pandas as pd
t = pd.date_range(end=pd.Timestamp.now(), periods=300, freq='T')
values = 100 + 10*np.sin(np.linspace(0,20,300)) + np.random.normal(0,2,300)
df = pd.DataFrame({'ts': t, 'requests': values})
df.to_csv('examples/sample_metrics.csv', index=False)
print('Wrote examples/sample_metrics.csv')