from langgraph.graph import StateGraph, START, END
from app.agents.state import WorkflowState
from app.agents.planner import planner_agent
from app.agents.executor import executor_agent
from app.agents.verifier import verifier_agent
from app.agents.reporter import reporter_agent

def build_graph():
    graph = StateGraph(WorkflowState)
    graph.add_node("planner", planner_agent)
    graph.add_node("executor", executor_agent)
    graph.add_node("verifier", verifier_agent)
    graph.add_node("reporter", reporter_agent)
    graph.add_edge(START, "planner")
    graph.add_edge("planner", "executor")
    graph.add_edge("executor", "verifier")
    graph.add_edge("verifier", "reporter")
    graph.add_edge("reporter", END)
    return graph.compile()
