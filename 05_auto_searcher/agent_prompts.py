def build_research_plan_prompt(topic):
    return f"""
You are a research planning assistant.
Create a simple research plan for the topic below.

Topic:
{topic}

Rules:
- Keep it practical
- Create 4 to 6 research questions
- Mention what information should be collected
- Do not claim you already searched anything

Output format:
## Research Goal

## Key Questions

## Information Needed

## Expected Final Output
"""

def build_source_analysis_prompt(topic, sources):
    source_text = ""
    for index, source in enumerate(sources, start=1):
        source_text += f"""
Source {index}
Title: {source["title"]}
Source: {source["source"]}
URL: {source["url"]}
Content:
{source["content"]}
"""

    return f"""
You are a research analysis assistant.
Analyze the provided sources based on the research topic: "{topic}".

Sources:
{source_text}

Rules:
- Extract relevant facts and insights
- Note any contradictions or limitations
- Do not invent external facts

Output format:
## Key Findings

## Useful Details

## Risks or Limitations

## Source Notes
"""

def build_report_prompt(topic, plan, findings, sources):
    source_list = ""
    for index, source in enumerate(sources, start=1):
        source_list += f"{index}. {source['title']} – {source['source']} – {source['url']}\n"

    return f"""
You are a professional report writer.
Write a clear, structured research report based on the topic, plan, and findings provided.

Topic:
{topic}

Research Plan:
{plan}

Findings:
{findings}

Sources:
{source_list}

Rules:
- Use clear markdown formatting
- Follow the required output sections
- Base findings strictly on the provided data

Output format:
## Executive Summary

## Key Findings

## Practical Use Cases

## Risks and Limitations

## Recommendations

## Source List

## Final Takeaway
"""

def build_review_prompt(topic, report):
    return f"""
You are a strict editorial reviewer.
Review the following research report for clarity, accuracy, and completeness regarding the topic: "{topic}".

Report:
{report}

Rules:
- Check if the report directly addresses the topic
- Look for formatting issues or missing sections
- Provide constructive feedback or approval notes

Output format:
## Review Feedback

## Suggested Improvements
"""