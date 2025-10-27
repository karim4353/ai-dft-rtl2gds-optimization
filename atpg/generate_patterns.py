#!/usr/bin/env python3
"""Generate synthetic patterns (binary vectors) for demo/testing."""
import csv, argparse, random, os
def gen(n, width, out):
    random.seed(1234)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "patterns.csv")
    with open(path, "w", newline='') as f:
        w = csv.writer(f)
        w.writerow(["pattern_id"] + [f"b{i}" for i in range(width)])
        for i in range(n):
            vec = [random.randint(0,1) for _ in range(width)]
            w.writerow([i] + vec)
    print("Wrote", path)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=200)
    p.add_argument("--width", type=int, default=8)
    p.add_argument("--out", default="atpg/patterns")
    args = p.parse_args()
    gen(args.n, args.width, args.out)
