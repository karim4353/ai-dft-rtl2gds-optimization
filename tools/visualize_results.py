#!/usr/bin/env python3
import pandas as pd, matplotlib.pyplot as plt, os
p='bench/results/summary.csv'
if not os.path.exists(p):
    print('No results found at',p); exit(0)
df=pd.read_csv(p)
print(df.to_string(index=False))
