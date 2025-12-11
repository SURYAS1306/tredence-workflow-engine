# Workflow Engine – Tredence AI Engineering Assignment

This project implements a minimal workflow/agent execution engine inspired by systems like LangGraph.  
The goal is to demonstrate backend engineering concepts such as node execution, state transitions, async processing, logging, and clean API design using FastAPI.

The engine allows defining nodes, linking them together, maintaining shared state, and executing a workflow step-by-step with support for loops and simple branching.

---

##  Features Implemented

### Workflow Engine
- Node-based execution model (each node is a Python function)
- Shared mutable state passed between nodes
- Deterministic transitions using `next_node`
- Conditional routing between nodes
- Loop support (repeat a node until a condition is met)

### Backend Capabilities
- Asynchronous execution for non-blocking workflows
- Execution time tracking per node
- Real-time logs streamed via WebSocket
- SQLite persistence for workflow runs
- Simple ASCII graph visualization

### Example Workflow Included
**Code Review Mini-Agent**
1. Extract functions  
2. Check complexity  
3. Detect issues  
4. Suggest improvements  
5. Loop until quality score reaches the given threshold  

This is a small rule-based workflow demonstrating how nodes transition and share state.

---

##  API Endpoints

### `POST /graph/create`
Creates a workflow graph.  
Optional parameter: `threshold` (default = 3)

**Response:**


{ "graph_id": "<uuid>" }


---

### `POST /graph/run`
Runs the graph with an initial state.

**Example body:**
{
"graph_id": "<uuid>",
"state": {}
}


**Response includes:**
- Final state  
- Execution log  
- Run ID  

---

### `GET /graph/state/{run_id}`
Returns the stored final state of a completed workflow run.

---

### `GET /graph/visualize/{graph_id}`
Returns a text representation of the workflow graph.

---

### `WS /ws/logs/{graph_id}`
Streams node-by-node execution logs over WebSocket in real time.

---

## ▶ Running the Project

Install dependencies:



pip install -r requirements.txt


Start the FastAPI server:



uvicorn app.main:app --reload


API will be available at:



http://localhost:8000


##  Project Structure



app/
├── main.py # API layer
├── db.py # SQLite persistence
├── engine/
│ ├── graph.py # Core workflow engine
│ ├── registry.py # Tool registry
│ ├── state.py # Optional Pydantic state model
│ └── node.py # Node abstraction
└── workflows/
└── code_review.py # Example workflow


---

##  Technologies Used
- FastAPI
- Python async / asyncio
- SQLite
- Pydantic
- Uvicorn

---

##  Possible Extensions (with more time)

These are enhancements that would naturally follow if deeper functionality were required:

- Add a small background worker for long-running tasks.
- Support parallel execution of independent nodes (DAG-style workflows).
- Replace ASCII visualization with Graphviz or Mermaid for clearer DAG rendering.
- Move persistence to Postgres or Redis for larger-scale usage.
- Add node-level retry logic and error propagation rules.
- Integrate authentication and rate limiting to harden the API for production.

---

## Notes

The current implementation focuses on clarity, correctness, and demonstrating workflow execution concepts.  
The design allows new workflows to be added easily by defining nodes and linking them through transitions.
