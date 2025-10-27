def test_smoke():
    # smoke: ensure main demo script is importable
    import bench.run_experiment as be
    assert callable(be.run_quick)
