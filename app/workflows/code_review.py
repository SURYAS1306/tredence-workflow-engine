from app.engine.node import Node


def extract_functions(state):
    state["functions"] = 3
    return state


def check_complexity(state):
    state["complexity"] = "medium"
    return state


def detect_issues(state):
    state["issues"] = 2
    return state


def suggest_improvements(state):
    state["quality_score"] = state.get("quality_score", 0) + 1
    return state


def build_workflow(threshold=3):
    return {
        "extract": Node("extract", extract_functions, next_node="complexity"),
        "complexity": Node("complexity", check_complexity, next_node="issues"),
        "issues": Node("issues", detect_issues, next_node="improve"),
        "improve": Node(
            "improve",
            suggest_improvements,
            next_node="improve",
            loop=True,
            condition=lambda st: st["quality_score"] < threshold
        ),
    }
