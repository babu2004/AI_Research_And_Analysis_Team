import json
import math

from agents.research_state import ResearchState
from llm.provider import client
from tools.data_calculator import calculate_growth, calculate_cagr

def data_node(state: ResearchState) -> dict:

    findings = state["research_findings"]

    if not findings:
        raise ValueError("No research findings availabe for data analysis.")
    
    print("\n [DATA AGENT] Extrating numberical evidence...")

    evidence = []

    for index, finding in enumerate(findings, start = 1):
        evidence.append({
            "id": index,
            "claim": finding["claim"],
            "explanation": finding["explanation"],
            "source": finding["source"],
            "source_title": finding["source_title"]
        })

    prompt = f"""
    
You are a quantitative research assistant.

Research topic: {state["topic"]}

Research evidence:
{json.dumps(evidence, ensure_ascii=False)}

Identify numerical comparisons supported by the evidence.

Return at most 3 comparisons in this JSON structure:

{{
    "comparisons": [
        {{
            "initial_value": 54.41,
            "final_value": 110.7,
            "years": 4,
            "unit": "USD billion",
            "description": "India EV market growth from 2025 to 2029",
            "source_id": 1
        }}
    ]
}}

Rules:
- Use only numerical values explicitly supported by the evidence.
- Never invent values or time periods.
- Both initial_value and final_value must be available.
- Include years only when the time period is supported.
- Every comparison must reference a valid source_id.
- Use numbers, not strings, for numerical fields.
- Return an empty comparisons list if no valid comparison exists.
- Return valid JSON only.
"""

    response = client.chat.completions.create(
        model = "openai/gpt-oss-120b",
        messages = [
            {
                "role": "system",
                "content": "you extract numerical evidence. Return valid JSON only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature = 0,
        max_tokens = 2000,
        response_format = {"type":"json_object"}
    )

    raw_output = response.choices[0].message.content

    if not raw_output:
        raise ValueError("LLM returned an empty response.")
    
    parsed = json.loads(raw_output)

    comparisons = parsed.get("comparisons",[])

    if not isinstance(comparisons,list):
        raise ValueError("Invalid comparisons format.")
    
    print(f"[DATA AGENT] Extracted {len(comparisons)} comparisons.")

    data_results = {
        "comparisons": []
    }

    for comparison in comparisons:

        source_id = comparison.get("source_id")

        if(
            not isinstance(source_id,int)
            or isinstance(source_id,bool)
            or not 1 <= source_id <= len(evidence)
        ):
            continue

        initial = comparison.get("initial_value")
        final = comparison.get("final_value")
        years = comparison.get("years")
        unit = comparison.get("unit","")
        description = comparison.get("description","")

        if not isinstance(initial,(int, float)) or isinstance(initial, bool) or not math.isfinite(initial) or initial <= 0:
            continue

        if (
            not isinstance(final,(int,float))
            or isinstance(final,bool)
            or not math.isfinite(final)
            or final <= 0
        ):
            continue

        if not isinstance(unit,str) or not isinstance(description, str):
            continue
        
        try:
            growth = calculate_growth(initial,final)

            result = {
                "description": description,
                "unit": unit,
                **growth,
                "source": evidence[source_id - 1]["source"],
                "source_title": evidence[source_id - 1]["source_title"]
            }

            # calculate CAGR only when the period is valid.
            if(
                isinstance(years,(int,float))
                and not isinstance(years,bool)
                and math.isfinite(years)
                and years > 0
            ):
                result["years"] = years
                result["cagr"] = calculate_cagr(initial, final, years)

                data_results["comparisons"].append(result)

        except (ValueError,TypeError, OverflowError) as error:
            print(f"[DATA AGENT WARNING] Skipping comparison: {error}")
            continue
            
        print(
            f"[DATA AGENT] successfully"
            f"{len(data_results['comparisons'])} comparisons."
        )

        return{
            "data_results": data_results,
            "task_status": {
                **state["task_status"],
                "data": "completed"
            }
        }
