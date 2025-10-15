def test_train_smoke():
    # ensure training script exists
    import os
    assert os.path.exists('ml/train_anomaly.py')
