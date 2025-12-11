from fastapi import FastAPI, WebSocket
from app.engine.graph import engine
from app.workflows.code_review import build_workflow

app = FastAPI()


@app.post("/graph/create")
async def create_graph(threshold: int = 3):
    graph_id = engine.create_graph(build_workflow(threshold))
    return {"graph_id": graph_id}


@app.post("/graph/run")
async def run_graph(graph_id: str, state: dict):
    final_state, log, run_id = await engine.run(graph_id, state)
    return {
        "run_id": run_id,
        "final_state": final_state,
        "log": log
    }


@app.get("/graph/state/{run_id}")
async def get_state(run_id: str):
    return engine.get_state(run_id)


@app.get("/graph/visualize/{graph_id}")
async def visualize(graph_id: str):
    return {"diagram": engine.visualize(graph_id)}


@app.websocket("/ws/logs/{graph_id}")
async def ws_logs(websocket: WebSocket, graph_id: str):
    await websocket.accept()
    for msg in engine.live_logs.get(graph_id, []):
        await websocket.send_text(msg)
    await websocket.close()


@app.get("/")
def home():
    return {"status": "Tredence Assignment Backend Running"}
