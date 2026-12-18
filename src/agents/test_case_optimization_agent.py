from anthropic import Anthropic
from google.colab import userdata


def test_case_optimization_agent(
    requirement,
    requirement_analysis,
    test_cases,
    evaluation_report
):
    """
    Agent 4:
    Optimizes generated QA test cases using evaluation feedback.
    """

    # 1. Validate input documents
    if not requirement.strip():
        raise ValueError("Original requirement cannot be empty.")

    if not requirement_analysis.strip():
        raise ValueError("Requirement analysis cannot be empty.")

    if not test_cases.strip():
        raise ValueError("Generated test cases cannot be empty.")

    if not evaluation_report.strip():
        raise ValueError("Evaluation report cannot be empty.")

    # 2. Retrieve API key securely
    api_key = userdata.get("ANTHROPIC_API_KEY")

    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY is missing from Colab Secrets.")

    client = Anthropic(api_key=api_key)

    # 3. Define Agent 4 instructions
    prompt = f"""
    You are a Senior QA Test Case Optimization Agent.

    Your task is to improve an existing QA test suite using feedback
    from a QA Evaluation Agent.

    ORIGINAL REQUIREMENT:
    {requirement}

    REQUIREMENT ANALYSIS:
    {requirement_analysis}

    GENERATED TEST CASES:
    {test_cases}

    QA EVALUATION REPORT:
    {evaluation_report}

    OPTIMIZATION RULES:

    1. Remove genuinely duplicate test cases.
    2. Preserve distinct test scenarios and meaningful coverage.
    3. Keep all original requirement IDs R1, R2, R3, R4 and R5
       where applicable.
    4. Add scenario traceability using P, N, V or S scenario IDs
       only when those IDs are present in the requirement analysis.
    5. Never invent scenario IDs, requirements, test data or
       expected results.
    6. Keep unresolved expected results explicitly marked TBD.
    7. Do not convert unspecified behavior into an assumed
       expected result.
    8. Make each test case independently executable where
       sufficient requirements are available.
    9. Separate test cases that combine multiple independent
       data sets.
    10. Explain which original test cases were merged, removed
        or retained.

    OUTPUT FORMAT:

    # Optimized QA Test Suite

    ## 1. Optimization Summary
    Give original count, optimized count and reduction.

    ## 2. Optimized Test Cases
    List each unique case with ID, requirement ID, valid scenario ID,
    preconditions, test data, concise steps and expected result.
    Keep unknown expected results as TBD.

    ## 3. Merging and Removal Log
    List original IDs merged or removed with a brief reason.

    ## 4. Unresolved Clarifications
    List only outstanding TBD behaviors.

    ## 5. Requirement Traceability
    Provide a compact mapping of optimized test IDs to requirement
    and scenario IDs.

    ## 6. Final Assessment
    State automation readiness and remaining blockers.

    OUTPUT CONTROL:
    - Use concise bullet points and compact test case descriptions.
    - Avoid repeating information across sections.
    - Preserve all distinct scenarios and requirement coverage.
    - Never invent requirements, IDs, test data or expected results.
    - Keep all unresolved behavior explicitly marked TBD.
    - Target a compact report of approximately 5,000-7,000 tokens.
    - Be evidence-based and faithful to the supplied inputs.
    """

    # 4. Call Claude API
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=12000,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    # 5. Check for incomplete responses
    if response.stop_reason == "max_tokens":
        raise RuntimeError(
            "Optimization response was truncated. "
            "Increase the token limit or reduce the input."
        )

    result = ""

    for block in response.content:
        if block.type == "text":
            result += block.text

    if not result.strip():
        raise RuntimeError(
            "Test Case Optimization Agent returned an empty response."
        )

    return result
