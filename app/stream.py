from __future__ import annotations
import random, time, threading
from typing import Callable, Iterable
from .config import settings
def read_lines(path: str) -> Iterable[str]:
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line: yield line
class DemoGenerator:
    def __init__(self, on_message: Callable[[str], None]):
        self.on_message = on_message
        self._stop = threading.Event()
    def start(self):
        def loop():
            msgs = list(read_lines(settings.demo_file))
            while not self._stop.is_set():
                msg = random.choice(msgs) if msgs else "I love this demo!"
                self.on_message(msg)
                delay = random.randint(settings.demo_min_delay_ms, settings.demo_max_delay_ms) / 1000.0
                time.sleep(delay)
        t = threading.Thread(target=loop, daemon=True); t.start(); return t
    def stop(self): self._stop.set()
