
from agents.analysis_agent import analysis_node


def test_analysis_node():

    state = {
        "topic": "Electric vehicle growth in India",

        "task_plan": ["research", "analysis", "data", "report"],

        "task_status": {
            "research": "completed",
            "analysis": "pending",
            "data": "pending",
            "report": "pending"
        },

        "research_findings": [
            {
                "claim": "India's EV market is projected to grow significantly by 2029.",
                "explanation": "Market forecasts indicate increasing EV adoption.",
                "category": "trend",
                "source": "https://www.mordorintelligence.com/industry-reports/india-electric-vehicle-market",
                "source_title": "India Electric Vehicle Market"
            },
            {
                "claim": "Demand for electric two-wheelers and three-wheelers is increasing.",
                "explanation": "Affordable electric mobility is attracting consumers.",
                "category": "trend",
                "source": "https://www.fortunebusinessinsights.com/india-electric-vehicle-market-106623",
                "source_title": "India EV Market Trends"
            },
            {
                "claim": "High upfront costs and inadequate charging infrastructure remain challenges.",
                "explanation": "These factors can limit EV adoption.",
                "category": "challenge",
                "source": "https://economictimes.indiatimes.com/",
                "source_title": "EV Growth Challenges"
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

    result = analysis_node(state)
    state.update(result)

    print("\n[ANALYSIS RESULTS]")

    for category, insights in state["analysis_insights"].items():

        print(f"\n{category.upper()}")

        for item in insights:
            print("\nInsight:", item["insight"])
            print("Reasoning:", item["reasoning"])
            print("Supporting evidence:", item["supporting_evidence"])

    assert state["task_status"]["analysis"] == "completed"
    assert state["analysis_insights"]

    print("\n[SUCCESS] Analysis Agent test passed!")


if __name__ == "__main__":
    test_analysis_node()
