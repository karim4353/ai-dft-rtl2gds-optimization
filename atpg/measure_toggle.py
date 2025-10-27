#!/usr/bin/env python3
"""Compute per-pattern toggle proxy: count transitions compared to previous pattern (simple proxy for switching)."""
import argparse, csv, os
def measure(patterns_csv, out_csv):
    with open(patterns_csv) as f:
        rows = list(csv.reader(f))
    header = rows[0]
    data = rows[1:]
    prev = [0]* (len(header)-1)
    out = []
    for r in data:
        pid = int(r[0])
        bits = list(map(int, r[1:]))
        toggles = sum(1 for a,b in zip(bits, prev) if a!=b)
        weight = sum(bits)
        out.append([pid, toggles, weight] + bits)
        prev = bits
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    with open(out_csv, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(["pattern_id","toggles","weight"] + header[1:])
        w.writerows(out)
    print('Wrote', out_csv)

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--patterns", default="atpg/patterns/patterns.csv")
    p.add_argument("--out", default="atpg/patterns_with_features.csv")
    args = p.parse_args()
    measure(args.patterns, args.out)
