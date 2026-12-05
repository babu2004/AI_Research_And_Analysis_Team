
from agents.data_agent import data_node


def test_data_node():

    state = {
        "topic": "Electric vehicle growth in India",

        "task_plan": ["research", "analysis", "data", "report"],

        "task_status": {
            "research": "completed",
            "analysis": "completed",
            "data": "pending",
            "report": "pending"
        },

        "research_findings": [
            {
                "claim": "India's EV market is projected to grow from USD 54.41 billion in 2025 to USD 110.7 billion in 2029.",
                "explanation": "The market forecast indicates significant expansion.",
                "category": "trend",
                "source": "https://www.mordorintelligence.com/industry-reports/india-electric-vehicle-market",
                "source_title": "India Electric Vehicle Market"
            }
        ],

        "analysis_insights": {},
        "data_results": {},
        "final_report": "",
        "next_agent": "",
        "error_log": [],
        "iteration_count": 0,
        "workflow_status": "running"
    }

    result = data_node(state)
    state.update(result)

    print("\n[DATA RESULTS]")

    for comparison in state["data_results"]["comparisons"]:
        for key, value in comparison.items():
            print(f"{key}: {value}")

    assert state["task_status"]["data"] == "completed"
    assert state["data_results"]["comparisons"]

    print("\n[SUCCESS] Data Agent test passed!")


if __name__ == "__main__":
    test_data_node()
