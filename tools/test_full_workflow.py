
from agents.graph import run_research_workflow


def test_full_workflow():
    topic = "Electric Vehicle Market in India"

    print("\n========== STARTING MULTI-AGENT WORKFLOW ==========")
    print(f"Research Topic: {topic}")

    result = run_research_workflow(topic)

    print("\n========== WORKFLOW RESULTS ==========")
    print("Workflow Status:", result["workflow_status"])
    print("Task Status:", result["task_status"])
    print("Research Findings:", len(result["research_findings"]))
    print("Analysis Categories:", list(result["analysis_insights"].keys()))
    print(
        "Data Comparisons:",
        len(result["data_results"].get("comparisons", []))
    )

    print("\n========== FINAL REPORT ==========")
    print(result["final_report"])

    assert result["workflow_status"] == "completed"
    assert all(
        status == "completed"
        for status in result["task_status"].values()
    )
    assert result["final_report"]

    print("\n[SUCCESS] Complete multi-agent workflow passed!")


if __name__ == "__main__":
    test_full_workflow()
