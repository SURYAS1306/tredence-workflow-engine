import uuid
import asyncio
import time
from app.db import save_run, load_run
from app.engine.node import Node


class GraphEngine:
    def __init__(self):
        self.graphs = {}
        self.runs = {}
        self.live_logs = {}

    def create_graph(self, nodes):
        graph_id = str(uuid.uuid4())
        self.graphs[graph_id] = nodes
        return graph_id

    async def execute_node(self, node, state):
        if asyncio.iscoroutinefunction(node.fn):
            return await node.fn(state)
        return node.fn(state)

    async def run(self, graph_id, state):
        run_id = str(uuid.uuid4())
        nodes = self.graphs[graph_id]
        current = list(nodes.keys())[0]
        log = []
        self.live_logs[graph_id] = []

        while current:
            node = nodes[current]

            start = time.time()
            state = await self.execute_node(node, state)
            duration = round(time.time() - start, 3)

            message = f"{node.name} executed in {duration}s"
            log.append(message)
            self.live_logs[graph_id].append(message)

            if node.loop:
                if not node.condition(state):
                    break

            if node.condition and not node.loop:
                current = node.condition(state)
            else:
                current = node.next_node

        save_run(run_id, state)
        self.runs[run_id] = state

        return state, log, run_id

    def get_state(self, run_id):
        return load_run(run_id)

    def visualize(self, graph_id):
        nodes = self.graphs[graph_id]
        diagram = ["Graph Structure:"]
        for name, node in nodes.items():
            arrow = f"{name} --> {node.next_node}"
            if node.loop:
                arrow += " (loop)"
            diagram.append(arrow)
        return "\n".join(diagram)


engine = GraphEngine()
