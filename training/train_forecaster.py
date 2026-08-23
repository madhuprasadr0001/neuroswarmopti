"""Train workload forecaster from the normalized schema in data/processed/workload.csv.
Columns: timestamp,cpu_usage,memory_usage,request_rate,latency_ms,target_cpu,target_memory.
"""
import argparse, joblib, pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('--input',default='data/processed/workload.csv'); p.add_argument('--output',default='models/workload_forecaster.joblib'); a=p.parse_args()
df=pd.read_csv(a.input,parse_dates=['timestamp']).sort_values('timestamp')
features=['cpu_usage','memory_usage','request_rate','latency_ms']; X=df[features]; y=df['target_cpu']; cut=int(len(df)*0.8); model=HistGradientBoostingRegressor(max_iter=250,random_state=42).fit(X.iloc[:cut],y.iloc[:cut]); pred=model.predict(X.iloc[cut:]); print({'MAE':mean_absolute_error(y.iloc[cut:],pred),'RMSE':mean_squared_error(y.iloc[cut:],pred)**0.5}); Path(a.output).parent.mkdir(parents=True,exist_ok=True); joblib.dump({'model':model,'features':features},a.output)
