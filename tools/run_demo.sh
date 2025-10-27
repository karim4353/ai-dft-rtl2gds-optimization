#!/usr/bin/env bash
set -e
echo "Running quick demo..."
python bench/run_experiment.py
echo "Demo finished. See bench/results/summary.csv and bench/detection_result.json"
