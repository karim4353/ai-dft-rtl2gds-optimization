#!/usr/bin/env python3
"""Create synthetic faults mapping to nets/modules."""
import json, argparse, random, os
def create(n_faults, out):
    random.seed(1234)
    faults = []
    modules = ['r0','r1','r2','alu','ctrl']
    for i in range(n_faults):
        faults.append({'id': i, 'module': random.choice(modules), 'net': f"net_{i}", 'type':'stuck_at'})
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out,'w') as f:
        json.dump(faults, f, indent=2)
    print('Wrote', out)

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--n', type=int, default=20)
    p.add_argument('--out', default='fault_injection/fault_list.json')
    args = p.parse_args()
    create(args.n, args.out)
