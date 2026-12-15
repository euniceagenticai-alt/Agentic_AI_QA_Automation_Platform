
from anthropic import Anthropic
from google.colab import userdata


def requirement_analysis_agent(requirement):
    """
    AI Agent:
    Analyzes software requirements and identifies QA scenarios.
    """

    # Retrieve API key securely
    api_key = userdata.get("ANTHROPIC_API_KEY")

    # Initialize Claude
    client = Anthropic(api_key=api_key)

    # Prompt Engineering
    prompt = f"""
    ROLE:
    You are a Senior QA Requirement Analysis Agent.

    TASK:
    Analyze the requirement and identify test scenarios.

    REQUIREMENT:
    {requirement}

    INSTRUCTIONS:
    1. Identify positive scenarios.
    2. Identify negative scenarios.
    3. Identify validation scenarios.
    4. Identify security-related scenarios.
    5. Do not invent unsupported requirements.
    6. Mention missing requirements.

    OUTPUT:
    Return a clear, structured QA analysis.
    """

    # Call Claude
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1200,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # Extract text response
    result = ""

    for block in response.content:
        if block.type == "text":
            result += block.text

    return result
