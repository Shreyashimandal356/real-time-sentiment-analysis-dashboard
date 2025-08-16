from app.sentiment import analyze
def test_sentiment_runs():
    out = analyze("I love this!")
    assert "label" in out and "score" in out and "pos_score" in out
    assert 0.0 <= out["pos_score"] <= 1.0
