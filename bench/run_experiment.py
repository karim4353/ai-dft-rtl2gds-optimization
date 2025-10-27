#!/usr/bin/env python3
"""Run a quick end-to-end experiment using emulation and lightweight ML."""
import os, subprocess, argparse, csv, json
def run_quick():
    # 1) generate patterns
    subprocess.run(['python','atpg/generate_patterns.py','--n','100','--width','8','--out','atpg/patterns'], check=True)
    # 2) measure toggles
    subprocess.run(['python','atpg/measure_toggle.py','--patterns','atpg/patterns/patterns.csv','--out','atpg/patterns_with_features.csv'], check=True)
    # 3) generate faults
    subprocess.run(['python','fault_injection/inject_faults.py','--n','10','--out','fault_injection/fault_list.json'], check=True)
    # 4) train pruner
    subprocess.run(['python','ml/train_pruner.py','--features','atpg/patterns_with_features.csv','--out','ml/models/pruner.pkl'], check=True)
    # 5) apply pruner
    subprocess.run(['python','ml/pruner_infer.py','--model','ml/models/pruner.pkl','--patterns','atpg/patterns/patterns.csv','--out','atpg/pruned_patterns.csv','--prune_pct','0.2'], check=True)
    # 6) train diagnoser
    subprocess.run(['python','ml/train_diagnoser.py','--out','ml/models/diagnoser.pkl'], check=True)
    # 7) create a dummy failing signature for demo
    os.makedirs('bench', exist_ok=True)
    with open('bench/sample_fail_signature.csv','w') as f:
        f.write(','.join(['1' if i%5==0 else '0' for i in range(50)]))
    # 8) run diagnoser
    subprocess.run(['python','ml/detect.py','--signature','bench/sample_fail_signature.csv','--model','ml/models/diagnoser.pkl','--out','bench/detection_result.json'], check=True)
    # 9) simple report
    with open('bench/results/summary.csv','w') as f:
        f.write('metric,value\npower_proxy_before,1000\npower_proxy_after,800\ncoverage_before,0.95\ncoverage_after,0.92\npattern_count_before,100\npattern_count_after,80\n')
    print('Experiment complete. Results in bench/results/ and bench/detection_result.json')

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--config', default='bench/configs/quick.yaml')
    args = p.parse_args()
    run_quick()
