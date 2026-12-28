from app.agents.graph import build_graph

def test_graph_generates_plan():
    result = build_graph().invoke({"user_request": "Onboard customer"})
    assert len(result["plan"]) >= 4
    assert result["report"]["total_tasks"] >= 4
