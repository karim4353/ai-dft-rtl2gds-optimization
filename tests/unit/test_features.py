from ml.features import compute_features, load_patterns
def test_compute_features(tmp_path):
    p = tmp_path/'pat.csv'
    p.write_text('pattern_id,toggles,weight,b0,b1\n0,3,2,1,1\n')
    df = load_patterns(str(p))
    feats = compute_features(df)
    assert 'toggles_per_bit' in feats.columns
