# -*- coding: utf-8 -*-
import numpy as np, pandas as pd
rng = np.random.default_rng(31)
# 15 分钟粒度，30 天
idx = pd.date_range("2022-12-01", periods=30*96, freq="15min")
hour = idx.hour + idx.minute/60
base = 30 + 60*np.exp(-((hour-14)**2)/18) + 40*np.exp(-((hour-20)**2)/8)
dow = idx.dayofweek.map(lambda d: 1.25 if d>=5 else 1.0)
noise = rng.normal(0, 8, len(idx))
demand = np.clip(base*dow + noise, 5, None).round().astype(int)
df = pd.DataFrame(dict(ts=idx, demand=demand))
df["date"]=df.ts.dt.date; df["dow"]=df.ts.dt.dayofweek; df["slot"]=df.ts.dt.hour*4+df.ts.dt.minute//15
df.to_csv("data/dataset.csv", index=False)
print("wrote intervals", len(df))
