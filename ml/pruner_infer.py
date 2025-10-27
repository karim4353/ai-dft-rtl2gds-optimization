#!/usr/bin/env python3
"""Score patterns and prune top-cost patterns."""
import argparse, joblib, os, pandas as pd
from ml.features import load_patterns, compute_features
def infer(model_pkl, patterns_csv, out_csv, prune_pct=0.2):
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    model = joblib.load(model_pkl)
    df = load_patterns(patterns_csv)
    feats = compute_features(df)
    preds = model.predict(feats)
    df2 = df.copy()
    df2['pred_cost'] = preds
    # prune highest predicted cost patterns
    cutoff = df2['pred_cost'].quantile(1.0 - prune_pct)
    pruned = df2[df2['pred_cost'] <= cutoff]
    pruned.to_csv(out_csv, index=False)
    print('Wrote pruned patterns to', out_csv)
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='ml/models/pruner.pkl')
    p.add_argument('--patterns', default='atpg/patterns/patterns.csv')
    p.add_argument('--out', default='atpg/pruned_patterns.csv')
    p.add_argument('--prune_pct', type=float, default=0.2)
    args = p.parse_args()
    infer(args.model, args.patterns, args.out, args.prune_pct)
