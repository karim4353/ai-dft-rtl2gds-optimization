#!/usr/bin/env python3
"""Train a diagnoser mapping failing signatures to module labels (synthetic)."""
import argparse, os, joblib
import pandas as pd, numpy as np
from sklearn.ensemble import RandomForestClassifier
def make_synthetic_dataset(n_samples=200, n_patterns=50):
    import random
    random.seed(1234)
    modules = ['r0','r1','r2','alu','ctrl']
    X = []
    y = []
    for i in range(n_samples):
        module = random.choice(modules)
        # signature: binary vector length n_patterns where certain patterns detect that module
        base = [0]*n_patterns
        # patterns that detect this module
        hits = random.sample(range(n_patterns), k=max(3, n_patterns//10))
        for h in hits:
            base[h] = 1
        # add noise
        sig = [ (b if random.random()>0.05 else 1-b) for b in base ]
        X.append(sig)
        y.append(module)
    return pd.DataFrame(X), pd.Series(y)
def main(out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    X,y = make_synthetic_dataset()
    model = RandomForestClassifier(n_estimators=20, random_state=0)
    model.fit(X,y)
    joblib.dump(model,out)
    print('Wrote diagnoser', out)
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--out', default='ml/models/diagnoser.pkl')
    args = p.parse_args()
    main(args.out)
