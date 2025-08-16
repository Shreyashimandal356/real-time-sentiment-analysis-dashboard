from __future__ import annotations
import os
from dataclasses import dataclass

@dataclass
class Settings:
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "5000"))
    model_name: str = os.getenv("MODEL_NAME", "distilbert-base-uncased-finetuned-sst-2-english")
    demo_mode: bool = os.getenv("DEMO_MODE", "true").lower() == "true"
    demo_file: str = os.getenv("DEMO_FILE", "data/sample_messages.txt")
    demo_min_delay_ms: int = int(os.getenv("DEMO_MIN_DELAY_MS", "300"))
    demo_max_delay_ms: int = int(os.getenv("DEMO_MAX_DELAY_MS", "1200"))
settings = Settings()
