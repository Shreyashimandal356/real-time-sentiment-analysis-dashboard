from __future__ import annotations
from dotenv import load_dotenv; load_dotenv()
from flask import Flask, request, send_from_directory, jsonify
from flask_socketio import SocketIO, emit
from .config import settings
from .schemas import IngestRequest
from .sentiment import analyze
from .stream import DemoGenerator
app = Flask(__name__, static_folder="../web", static_url_path="/")
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="eventlet")
@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")
@app.post("/ingest")
def ingest():
    try:
        payload = IngestRequest.model_validate_json(request.data)
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    text = payload.text
    result = analyze(text)
    packet = {"text": text, **result}
    socketio.emit("sentiment", packet, namespace="/stream")
    return jsonify(packet)
@socketio.on("connect", namespace="/stream")
def _connect():
    emit("hello", {"message": "connected"})
def main():
    if settings.demo_mode:
        DemoGenerator(lambda msg: socketio.emit("sentiment", {"text": msg, **analyze(msg)}, namespace="/stream")).start()
    print(f"Serving on http://{settings.host}:{settings.port}  (demo_mode={settings.demo_mode})")
    socketio.run(app, host=settings.host, port=settings.port)
if __name__ == "__main__":
    main()
