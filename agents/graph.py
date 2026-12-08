
from langgraph.graph import StateGraph, START, END

from agents.research_state import ResearchState
from agents.supervisor import create_task_plan, supervisor_router

from agents.research_agent import research_node
from agents.analysis_agent import analysis_node
from agents.data_agent import data_node
from agents.report_agent import report_node


def supervisor_node(state: ResearchState) -> dict:
    """
    Initialize the task plan on the first run.
    On subsequent runs, decide which agent should execute next.
    """
    if not state.get("task_plan"):
        print("\n[SUPERVISOR] Creating task plan...")
        return create_task_plan(state)

    print("\n[SUPERVISOR] Checking task progress...")
    return supervisor_router(state)


def route_to_agent(state: ResearchState) -> str:
    """Route execution based on the supervisor's decision."""
    next_agent = state["next_agent"]

    if next_agent not in {
        "research",
        "analysis",
        "data",
        "report",
        "end",
    }:
        raise ValueError(f"Unknown agent route: {next_agent}")

    return next_agent


# Create the graph
builder = StateGraph(ResearchState)

# Register nodes
builder.add_node("supervisor", supervisor_node)
builder.add_node("research", research_node)
builder.add_node("analysis", analysis_node)
builder.add_node("data", data_node)
builder.add_node("report", report_node)

# Starting point
builder.add_edge(START, "supervisor")

# Supervisor decides which agent runs next
builder.add_conditional_edges(
    "supervisor",
    route_to_agent,
    {
        "research": "research",
        "analysis": "analysis",
        "data": "data",
        "report": "report",
        "end": END,
    },
)

# Each specialist returns control to the supervisor
builder.add_edge("research", "supervisor")
builder.add_edge("analysis", "supervisor")
builder.add_edge("data", "supervisor")
builder.add_edge("report", "supervisor")

# Compile the graph
research_graph = builder.compile()


def run_research_workflow(topic: str) -> dict:
    """Run the complete research workflow for a given topic."""

    initial_state: ResearchState = {
        "topic": topic,
        "task_plan": [],
        "task_status": {},
        "next_agent": "",
        "research_findings": [],
        "analysis_insights": {},
        "data_results": {},
        "final_report": "",
        "error_log": [],
        "iteration_count": 0,
        "workflow_status": "pending",
    }

    return research_graph.invoke(initial_state)
