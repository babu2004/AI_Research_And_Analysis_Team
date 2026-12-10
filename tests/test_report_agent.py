
from agents.report_agent import report_node


def test_report_agent():
    state = {
        "topic": "Electric Vehicle Market in India",
        "task_plan": ["research", "analysis", "data", "report"],
        "task_status": {
            "research": "completed",
            "analysis": "completed",
            "data": "completed",
            "report": "pending",
        },
        "next_agent": "report",
        "research_findings": [
            {
                "claim": "The India EV market is projected to grow.",
                "explanation": (
                    "The market is projected to increase from "
                    "USD 54.41 billion in 2025 to USD 110.7 billion in 2029."
                ),
                "category": "trend",
                "source": (
                    "https://www.mordorintelligence.com/"
                    "industry-reports/india-electric-vehicle-market"
                ),
                "source_title": "India Electric Vehicle Market",
            },
            {
                "claim": "Electric two-wheelers and three-wheelers "
                         "represent growth opportunities.",
                "explanation": "These segments may support market expansion.",
                "category": "opportunity",
                "source": "https://example.com/ev-opportunities",
                "source_title": "EV Market Opportunities",
            },
            {
                "claim": "Charging infrastructure remains a challenge.",
                "explanation": (
                    "Infrastructure limitations can affect EV adoption."
                ),
                "category": "challenge",
                "source": "https://example.com/ev-challenges",
                "source_title": "EV Infrastructure Challenges",
            },
        ],
        "analysis_insights": {
            "opportunities": [
                {
                    "insight": "Growth potential in electric two-wheelers.",
                    "reasoning": "This segment may benefit from increasing adoption.",
                    "supporting_evidence": [
                        {
                            "claim": "Electric two-wheelers and three-wheelers "
                                     "represent growth opportunities.",
                            "source": "https://example.com/ev-opportunities",
                            "source_title": "EV Market Opportunities",
                        }
                    ],
                }
            ], 
            "challenges": [
                {
                    "insight": "Charging infrastructure limitations.",
                    "reasoning": "Insufficient infrastructure can slow adoption.",
                    "supporting_evidence": [
                        {
                            "claim": "Charging infrastructure remains a challenge.",
                            "source": "https://example.com/ev-challenges",
                            "source_title": "EV Infrastructure Challenges",
                        }
                    ],
                }
            ],
            "trends": [
                {
                    "insight": "Projected growth in India's EV market.",
                    "reasoning": "The supplied market estimate indicates expansion.",
                    "supporting_evidence": [
                        {
                            "claim": "The India EV market is projected to grow.",
                            "source": (
                                "https://www.mordorintelligence.com/"
                                "industry-reports/india-electric-vehicle-market"
                            ),
                            "source_title": "India Electric Vehicle Market",
                        }
                    ],
                }
            ],
        },
        "data_results": {
            "comparisons": [
                {
                    "description": "India EV market growth from 2025 to 2029",
                    "unit": "USD billion",
                    "initial_value": 54.41,
                    "final_value": 110.7,
                    "absolute_change": 56.29,
                    "percentage_change": 103.46,
                    "years": 4,
                    "cagr": 19.43,
                    "source": (
                        "https://www.mordorintelligence.com/"
                        "industry-reports/india-electric-vehicle-market"
                    ),
                    "source_title": "India Electric Vehicle Market",
                }
            ]
        },
        "final_report": "",
        "error_log": [],
        "iteration_count": 3,
        "workflow_status": "running",
    }

    result = report_node(state)

    assert result["final_report"]
    assert len(result["final_report"]) > 100
    assert result["task_status"]["report"] == "completed"

    print("\n========== GENERATED REPORT ==========\n")
    print(result["final_report"])

    print("\n[SUCCESS] Report Agent test passed!")


if __name__ == "__main__":
    test_report_agent()
