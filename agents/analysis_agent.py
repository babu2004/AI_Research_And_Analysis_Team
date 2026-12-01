
import json

from agents.research_state import ResearchState
from llm.provider import client


def analysis_node(state: ResearchState) -> dict:

    findings = state["research_findings"]

    if not findings:
        raise ValueError("No research findings available for analysis.")

    print("\n[ANALYSIS AGENT] Analyzing research findings...")

    evidence = []

    for index, finding in enumerate(findings, start=1):
        evidence.append({
            "id": index,
            "claim": finding["claim"],
            "explanation": finding["explanation"],
            "category": finding["category"],
            "source": finding["source"],
            "source_title": finding["source_title"]
        })

    prompt = f"""
You are a business research analyst.

Research topic: {state["topic"]}

Research evidence:
{json.dumps(evidence, ensure_ascii=False)}

Analyze the supplied evidence.

Return JSON in this exact structure:

{{
    "opportunities": [
        {{
            "insight": "Identified opportunity",
            "reasoning": "Why this is an opportunity",
            "evidence_ids": [1]
        }}
    ],
    "challenges": [
        {{
            "insight": "Identified challenge",
            "reasoning": "Why this is a challenge",
            "evidence_ids": [2]
        }}
    ],
    "trends": [
        {{
            "insight": "Identified trend",
            "reasoning": "Why this trend matters",
            "evidence_ids": [1, 3]
        }}
    ]
}}

Rules:
- Use only the supplied research evidence.
- Do not invent statistics or facts.
- Distinguish evidence from your interpretation.
- Every insight must reference at least one valid evidence ID.
- Do not repeat the same insight.
- Keep explanations concise.
- Empty lists are allowed when evidence is insufficient.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are an analytical assistant. Return valid JSON only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_tokens=2500,
        response_format={"type": "json_object"}
    )

    raw_output = response.choices[0].message.content
    parsed = json.loads(raw_output)

    analysis = {}

    for category in ["opportunities", "challenges", "trends"]:

        validated_items = []

        for item in parsed.get(category, []):

            insight = item.get("insight", "").strip()
            reasoning = item.get("reasoning", "").strip()
            evidence_ids = item.get("evidence_ids", [])

            if not insight or not reasoning:
                continue

            if not isinstance(evidence_ids, list):
                continue

            valid_ids = list(dict.fromkeys(
                evidence_id
                for evidence_id in evidence_ids
                if isinstance(evidence_id, int)
                and 1 <= evidence_id <= len(evidence)
            ))

            if not valid_ids:
                continue

            supporting_evidence = [
                {
                    "claim": evidence[evidence_id - 1]["claim"],
                    "source": evidence[evidence_id - 1]["source"],
                    "source_title": evidence[evidence_id - 1]["source_title"]
                }
                for evidence_id in valid_ids
            ]

            validated_items.append({
                "insight": insight,
                "reasoning": reasoning,
                "supporting_evidence": supporting_evidence
            })

        analysis[category] = validated_items

    if not any(analysis.values()):
        raise ValueError("No valid analytical insights were generated.")

    print("[ANALYSIS AGENT] Analysis completed.")

    return {
        "analysis_insights": analysis,
        "task_status": {
            **state["task_status"],
            "analysis": "completed"
        }
    }
