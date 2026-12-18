"""
Agent 6: Failure Analysis Agent

Analyzes failed browser tests using Claude.
"""

from anthropic import Anthropic
from google.colab import userdata


def failure_analysis_agent(execution_report):

    # 1. Validate input
    if not isinstance(execution_report, dict):
        raise ValueError("Execution report must be a dictionary.")

    if "results" not in execution_report:
        raise ValueError("Execution report is missing test results.")

    # 2. Identify failed tests
    failed_tests = [
        test for test in execution_report["results"]
        if test.get("status") == "FAIL"
    ]

    print("Failure Analysis Agent started.")
    print("Failed tests found:", len(failed_tests))

    # 3. Avoid unnecessary AI calls
    if not failed_tests:
        return {
            "agent": "Failure Analysis Agent",
            "status": "success",
            "total_failures": 0,
            "analysis": "No failed tests found. No failure analysis is required."
        }

    # 4. Retrieve API key securely
    api_key = userdata.get("ANTHROPIC_API_KEY")

    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY is missing from Colab Secrets.")

    client = Anthropic(api_key=api_key)

    # 5. Prepare evidence for Claude
    failure_details = "\n".join([
        f"Test ID: {test.get('test_id')}\n"
        f"Test Name: {test.get('test_name')}\n"
        f"Observed Details: {test.get('details')}"
        for test in failed_tests
    ])

    # 6. Ask Claude to investigate
    prompt = f"""
You are an experienced Senior QA Failure Analysis Agent.

Analyze the following failed browser test results.

{failure_details}

For each failure:
1. Explain what was observed.
2. Identify possible root causes.
3. Clearly label root causes as hypotheses unless evidence confirms them.
4. Recommend debugging steps.
5. Suggest the next QA action.

Rules:
- Do not invent application behavior.
- Do not claim a root cause is confirmed without evidence.
- Distinguish observed facts from assumptions.
- Provide practical recommendations for a QA engineer.
"""

    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=2500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    if response.stop_reason == "max_tokens":
        raise RuntimeError("Failure analysis response was truncated.")

    analysis = "".join(
        block.text
        for block in response.content
        if block.type == "text"
    )

    if not analysis.strip():
        raise RuntimeError("Claude returned an empty analysis.")

    # 7. Return structured analysis
    return {
        "agent": "Failure Analysis Agent",
        "status": "success",
        "total_failures": len(failed_tests),
        "analysis": analysis
    }
