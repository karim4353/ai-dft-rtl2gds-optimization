#!/usr/bin/env python3
"""Train a lightweight pruner model predicting pattern cost (proxy = toggles).")"""
import argparse, os, joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from ml.features import load_patterns, compute_features
def main(features_csv, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    df = load_patterns(features_csv)
    X = compute_features(df).drop(columns=[], errors='ignore')
    y = df['toggles']
    model = RandomForestRegressor(n_estimators=10, random_state=0)
    model.fit(X, y)
    joblib.dump(model, out)
    print('Wrote model', out)
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--features', default='atpg/patterns_with_features.csv')
    p.add_argument('--out', default='ml/models/pruner.pkl')
    args = p.parse_args()
    main(args.features, args.out)
