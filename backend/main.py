# backend/app/main.py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI(title="Realtime Network Visualizer", version="0.1.0")

# --- Health check (HTTP) ---
@app.get("/api/v1/status")
async def status():
    return {"status": "ok"}

# --- WebSocket endpoint (minimal stub) ---
@app.websocket("/ws/graph")
async def ws_graph(ws: WebSocket):
    await ws.accept()
    try:
        # Keep the socket open; we’ll add real logic later.
        while True:
            _ = await ws.receive_text()  # no-op for now
            # echo back a minimal ack so you can see traffic works
            await ws.send_json({"type": "ack", "payload": {"for": "unknown"}})
    except WebSocketDisconnect:
        pass
