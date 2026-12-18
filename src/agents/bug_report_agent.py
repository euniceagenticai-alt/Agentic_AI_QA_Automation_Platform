from anthropic import Anthropic
from google.colab import userdata


def bug_report_agent(failure_analysis):

    """
    Agent 7:
    Converts Agent 6 failure analysis into a structured bug report.
    """

    print("Bug Report Agent started.")

    if not isinstance(failure_analysis, dict):
        raise ValueError("Failure analysis must be a dictionary.")

    if failure_analysis.get("status") != "success":
        return {
            "agent": "Bug Report Generation Agent",
            "status": "skipped",
            "reason": "Failure analysis was not successful."
        }

    if failure_analysis.get("total_failures", 0) == 0:
        return {
            "agent": "Bug Report Generation Agent",
            "status": "no_bug",
            "reason": "No failed tests were found."
        }

    api_key = userdata.get("ANTHROPIC_API_KEY")

    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY is missing.")

    client = Anthropic(api_key=api_key)

    prompt = f"""
You are a Senior QA Bug Report Generation Agent.

Create a structured defect report using ONLY the supplied
failure analysis.

FAILURE ANALYSIS:
{failure_analysis.get("analysis", "")}

Requirements:

1. Provide a concise bug title.
2. Identify the affected test case.
3. Provide reproduction steps only when supported by evidence.
4. State expected and actual results.
5. Include available evidence.
6. Suggest severity and priority with rationale.
7. Clearly distinguish confirmed facts from hypotheses.
8. Identify missing information.
9. Do not invent environment details or root causes.
10. Mark the report as requiring human review.

IMPORTANT:
This project may use synthetic test failures.
If the supplied failure analysis identifies a simulated
or synthetic failure, clearly label the report as synthetic.

Return these sections:
- Bug Title
- Test Case ID
- Environment
- Preconditions
- Steps to Reproduce
- Expected Result
- Actual Result
- Evidence
- Suspected Root Cause (unconfirmed if not proven)
- Severity and Priority Recommendation
- Missing Information
- Human Review Status
"""

    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=3000,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    if response.stop_reason == "max_tokens":
        raise RuntimeError("Bug report response was truncated.")

    report = "".join(
        block.text
        for block in response.content
        if block.type == "text"
    ).strip()

    if not report:
        raise RuntimeError("Claude returned an empty bug report.")

    return {
        "agent": "Bug Report Generation Agent",
        "status": "success",
        "bug_report": report,
        "is_synthetic": True,
        "submission_status": "DRAFT - HUMAN REVIEW REQUIRED",
        "external_submission_allowed": False
    }
