# Synthetic datasets

Datasets are generated with deterministic RNG seeds for reproducibility.
- Patterns: binary vectors saved as CSV (pattern_id, bits...)
- Faults: JSON list of stuck-at faults mapped to synthetic nets/modules.

Seed: 1234 (default). See `atpg/generate_patterns.py` and `fault_injection/inject_faults.py`.
