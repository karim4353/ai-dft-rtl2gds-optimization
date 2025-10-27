"""Feature engineering for patterns."""
import pandas as pd
def load_patterns(csvpath):
    df = pd.read_csv(csvpath)
    return df
def compute_features(df):
    # df expected to have columns: pattern_id, toggles, weight, b0..bN
    feats = df[['pattern_id','toggles','weight']].copy()
    # add normalized toggles per bit
    feats['toggles_per_bit'] = feats['toggles'] / (df.shape[1]-3)
    return feats.set_index('pattern_id')
