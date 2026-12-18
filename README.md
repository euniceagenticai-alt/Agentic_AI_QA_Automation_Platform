# Agentic AI QA Automation Platform

An AI-powered seven-agent QA automation platform using Anthropic Claude, LangGraph, and Playwright.

## Project Overview

This project demonstrates how specialized AI agents collaborate to analyze software requirements, generate and optimize test cases, execute browser tests, analyze failures, and prepare draft bug reports.

## Architecture

```mermaid
flowchart TD
    A["Software Requirement Input"] --> B["Agent 1: Requirement Analysis"]
    B --> C["Agent 2: Test Case Generation"]
    C --> D["Agent 3: QA Evaluation"]
    D --> E["Agent 4: Test Case Optimization"]
    E --> F["Agent 5: Browser Automation"]
    F --> G{"Any test failures?"}
    G -->|No| H["Workflow Complete"]
    G -->|Yes| I["Agent 6: Failure Analysis"]
    I --> J{"Failures identified?"}
    J -->|No| H
    J -->|Yes| K["Agent 7: Bug Report Generation"]
    K --> L["Draft - Human Review Required"]
    L --> H
```

## Seven Specialized Agents

| Agent | Responsibility |
|---|---|
| Agent 1 | Requirement analysis and scenario identification |
| Agent 2 | Structured test case generation |
| Agent 3 | QA evaluation and coverage review |
| Agent 4 | Test case optimization and duplicate reduction |
| Agent 5 | Browser automation using Playwright |
| Agent 6 | Failure analysis and root-cause hypotheses |
| Agent 7 | Draft bug report generation |

## Technology Stack

- Python
- Anthropic Claude API
- LangGraph
- Playwright
- Google Colab and Google Drive
- Git and GitHub
- JSON and Markdown

## Demonstration Results

The initial demonstration tests a synthetic login application.

| Browser test metric | Result |
|---|---:|
| Total tests | 6 |
| Passed | 6 |
| Failed | 0 |

The no-failure route completed successfully. Agents 6 and 7 were skipped because no browser failures were reported.

## Agentic AI Concepts Implemented

1. Prompt engineering through specialized agent instructions.
2. LLM integration using Anthropic Claude.
3. Specialized multi-agent architecture.
4. LangGraph orchestration and workflow state.
5. Conditional routing based on browser execution results.
6. Playwright tool use for browser testing.
7. Output validation and scenario traceability checks.
8. AI-assisted QA evaluation.
9. JSON and Markdown reporting.

## Safety and Human Review

- API credentials are stored in runtime secrets.
- Browser execution uses predefined approved scenarios.
- Failure analysis distinguishes evidence from hypotheses.
- Bug reports remain drafts requiring human review.
- External issue submission is disabled.
- The login application is a synthetic test fixture, not production authentication.

## Current Limitations and Future Enhancements

- Automatically convert all optimized test cases into browser scenarios.
- Add persistent conversational memory.
- Add RAG-based QA knowledge retrieval.
- Implement actual human approval pause and resume.
- Integrate GitHub Issues and Jira.
- Add CI/CD, monitoring, and production deployment.

## Running the Project

The project was developed in Google Colab with Google Drive persistence.
Configure the Anthropic API key through Colab Secrets before executing LLM agents.

```bash
pip install anthropic langgraph playwright
playwright install --with-deps chromium
```

## Portfolio Learning Outcomes

- Agentic AI architecture and multi-agent collaboration
- Prompt engineering and LLM integration
- LangGraph orchestration
- AI-assisted QA automation
- Browser testing with Playwright
- Failure investigation and defect reporting
- Security guardrails and GitHub version control

## Repository

https://github.com/euniceagenticai-alt/Agentic_AI_QA_Automation_Platform

Educational prototype: this project demonstrates an AI-assisted QA workflow and is not a fully production-hardened autonomous testing system.
