#!/usr/bin/env python3
"""Run diagnoser on a signature CSV (one row of pattern hits)."""
import argparse, joblib, pandas as pd, json, os
def run(model_pkl, signature_csv, out_json):
    model = joblib.load(model_pkl)
    df = pd.read_csv(signature_csv, header=None)
    pred = model.predict(df)[0]
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json,'w') as f:
        json.dump({'prediction': pred}, f)
    print('Wrote', out_json)
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--signature', default='bench/sample_fail_signature.csv')
    p.add_argument('--model', default='ml/models/diagnoser.pkl')
    p.add_argument('--out', default='bench/detection_result.json')
    args = p.parse_args()
    run(args.model, args.signature, args.out)
