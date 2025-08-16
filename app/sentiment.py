from __future__ import annotations
from transformers import pipeline
from functools import lru_cache
from .config import settings
@lru_cache(maxsize=1)
def get_pipeline():
    return pipeline("sentiment-analysis", model=settings.model_name)
def analyze(text: str):
    nlp = get_pipeline()
    out = nlp(text[:512])[0]
    label = out["label"].upper()
    score = float(out["score"])
    pos_score = 1.0 - score if "NEG" in label else score
    return {"label": label, "score": score, "pos_score": pos_score}
