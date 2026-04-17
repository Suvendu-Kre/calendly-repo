# Agentic Project

This project implements an AI agent using the Langchain framework.

## Overview

The agent is designed to automate the execution of the Calendly MCP test suite, validating system functionality and performance. It leverages the Gemini model via Vertex AI for natural language understanding and tool orchestration.

## Architecture

The project follows a modular architecture:

-   **`config/`**: Contains configuration files (e.g., `config.yaml` for agent settings).
-   **`data/`**: Stores data, including datasets, memory (long-term and short-term), and tool-specific data.
-   **`agents/`**: Implements the main agent logic (`main_agent.py`).
-   **`tools/`**: Defines the tools the agent can use (`tool_manager.py`).
-   **`workflows/`**: Defines agent workflow logic (`default_workflow.py`).
-   **`observability/`**: Provides monitoring and logging capabilities (`monitoring.py`).
-   **`guardrails/`**: Implements input/output validation and content filtering (`safety.py`).
-   **`error_handling/`**: Handles errors with retry logic and circuit breakers (`handler.py`).
-   **`gcp/`**: Contains GCP deployment utilities (`deploy.py`).
-   **`github/workflows/`**: Defines CI/CD pipelines.
-   **`tests/`**: Includes unit tests (`test_agent.py`).
-   **`Dockerfile`**: Defines the container image.
-   **`requirements.txt`**: Lists Python dependencies.
-   **`setup.sh`**, **`setup.bat`**: Setup scripts for Linux/macOS and Windows.
-   **`.gitignore`**: Specifies files to ignore in Git.
-   **`main.py`**: The main application entry point (FastAPI server).
-   **`README.md`**: This documentation.

## Getting Started

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd <project_directory>
    ```

2.  **Create and activate a virtual environment:**

    *   **Linux/macOS:**

        ```bash
        ./setup.sh
        ```

    *   **Windows:**

        ```bash
        setup.bat
        ```

3.  **Configure environment variables:**

    *   Copy `.env.example` to `.env` and fill in your GCP credentials and any necessary tool-specific API keys.

4.  **Run the application:**

    ```bash
    python main.py
    ```

    The server will start at `http://0.0.0.0:8081` (or a different port if 8081 is in use).

## API Endpoints

-   **`GET /health`**: Health check endpoint.
-   **`POST /chat`**: Chat endpoint. Accepts a JSON payload with a `message` key and returns a JSON payload with a `response` key.

    ```json
    # Request
    {
      "message": "What is 2 + 2?"
    }

    # Response
    {
      "response": "4"
    }
    ```

## Configuration

The agent's behavior is configured through `config/config.yaml`.  Key parameters include:

-   `agent_name`: The name of the agent.
-   `agentic_framework`: The agentic framework used (Langchain).
-   `llm_provider`: The LLM provider (Vertex AI).
-   `model`: The LLM model to use (gemini-2.0-flash-001).
-   `system_prompt`: The system prompt for the agent.
-   `memory_enabled`: Whether to enable memory.
-   `security_auth_type`: The authentication type.
-   `rate_limit`: The rate limit for API calls.
-   `encryption`: Whether to enable encryption.
-   `content_filtering`: Whether to enable content filtering.
-   `error_handling_ai_managed`: Whether error handling is AI-managed.
-   `retry_attempts`: The number of retry attempts.
-   `retry_strategy`: The retry strategy (exponential).
-   `timeout`: The timeout for API calls.
-   `input_validation`: Whether to enable input validation.
-   `output_validation`: Whether to enable output validation.
-   `explainability`: Whether to enable explainability.
-   `deployment_platform`: The deployment platform (GCP).
-   `region`: The deployment region.

## Tools

The agent uses the following tools:

-   **`calculate`**: Evaluates mathematical expressions.
-   **`mcp_test_suite_status`**: Simulates checking the status of the Calendly MCP test suite.
-   **`mcp_get_test_results`**: Simulates retrieving the results of a specific Calendly MCP test.

## Observability

The project includes basic observability features:

-   **Logging:** Logs requests and errors to the console.
-   **Request Processing Time:** Measures and logs the time taken to process each request.

## Error Handling

The project implements error handling with retry logic:

-   **Retry:** Retries failed function calls with exponential backoff.

## Deployment

The project can be deployed to GCP using the provided `gcp/deploy.py` script (placeholder).  The `github/workflows/cd.yml` file defines a CI/CD pipeline for automated deployment.

## Testing

Unit tests are located in the `tests/` directory.  Run the tests using:

```bash
pytest
```