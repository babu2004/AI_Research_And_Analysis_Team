import json 

from agents.research_state import ResearchState
from llm.provider import client 

def report_node(state: ResearchState) -> dict:
    findings = state["research_findings"]
    analysis = state["analysis_insights"]
    data = state["data_results"]

    if not findings:
        raise ValueError("NO Research findings available for this report.")

    if not analysis:
        raise ValueError("No analysis insights available for this report.")
    
    print("[REPORT AGENT] Generating research report.")

    report_inputs = {
        "topic": state["topic"],
        "research_findings": findings,
        "analysis_insights": analysis,
        "data_results": data
    }

    prompt = f"""
Create a professional Markdown research report using ONLY the
information provided below.

RESEARCH INPUTS:
{json.dumps(report_inputs, indent=2)}

Use this structure:

# Research Report: [Topic]

## 1. Executive Summary
Summarize the most important findings and conclusions.

## 2. Research Findings
Present the key facts and evidence discovered by the Research Agent.

## 3. Market Opportunities
Explain the opportunities identified by the Analysis Agent.

## 4. Challenges
Explain the challenges identified by the Analysis Agent.

## 5. Industry Trends
Summarize the trends identified by the Analysis Agent.

## 6. Quantitative Analysis
Present the numerical comparisons, percentage changes, and CAGR
provided by the Data Agent. Include units and time periods.

## 7. Conclusion
Provide a balanced conclusion based on the supplied evidence.

## 8. Sources
List the source titles and URLs provided in the research findings
and supporting evidence. Avoid duplicate URLs.

IMPORTANT RULES:
- Do not invent facts, statistics, dates, or sources.
- Do not introduce outside knowledge.
- Preserve the meaning and units of numerical results.
- Clearly describe projections as projections, not confirmed outcomes.
- If a section has insufficient evidence, say so.
- Connect important claims to their supplied source URLs.
- Return the report in Markdown only. Do not wrap it in code fences.
"""

    response = client.chat.completions.create(
        model ="openai/gpt-oss-120b",
        messages = [
            {
                "role":"system",
                "content":(
                    "You are a professional research report writer. "
                    "Be accurate, evidence-based, and transparent "
                    "about limitations."
                ),
            },
            {
                "role":"user",
                "content": prompt
            }
        ],
        temperature=0,
        max_tokens = 3000,
    )

    report = response.choices[0].message.content

    if not report or not report.strip():
        raise ValueError("Report generation returned empty content.")
    print("[REPORT AGENT] Report generated successfully. ")

    return{
        "final_report": report.strip(),
        "task_status":{
            **state["task_status"],
            "report":"completed",
        },
    }