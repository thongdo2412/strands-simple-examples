# Strands Agentic Chatbot A2A

A framework for building and deploying agentic AI systems using the Strands library with agent-to-agent (A2A) communication capabilities.

## Overview

This project implements a multi-agent system where a supervisor agent can coordinate with specialized agents to complete complex tasks. Currently, the project includes:

- **Supervisor Agent**: A superintelligent agent that coordinates with specialized agents
- **Market Research Agent**: A specialized agent for market research tasks

The system uses the Strands framework and leverages agent-to-agent (A2A) communication to enable seamless collaboration between different AI agents.

## Prerequisites

- Python 3.11+ (as specified in pyproject.toml)
- Docker and Docker Compose
- AWS Bedrock access (for Claude models)
- uv (Python package installer)

## Dependencies

The project relies on the following Strands libraries:
- `strands-agents`
- `strands-agents-tools`
- `strands-agents-builder`

## Installation

1. Clone this repository
2. Create a `.env` file in the root directory with your AWS credentials:
   ```
   AWS_ACCESS_KEY_ID=your_access_key
   AWS_SECRET_ACCESS_KEY=your_secret_key
   AWS_REGION=your_aws_region
   AWS_BEDROCK_RUNTIME_ENDPOINT=your_bedrock_endpoint (optional)
   ```
3. Install the required dependencies using uv:
   ```bash
   uv pip install .
   ```

## AWS Credentials

The project requires AWS credentials to access AWS Bedrock for Claude models. The credentials should be stored in the `.env` file in the project root directory. 

The required credentials are:
- `AWS_ACCESS_KEY_ID`: Your AWS access key
- `AWS_SECRET_ACCESS_KEY`: Your AWS secret key
- `AWS_REGION`: Your AWS region (e.g., us-east-1, us-west-2)

You can obtain these credentials from your AWS Console under IAM > Users > Security Credentials.

## Project Structure

```
├── __init__.py               # Package initialization
├── .env                      # Environment variables (AWS credentials)
├── .gitignore                # Git ignore file
├── .python-version           # Python version specification
├── docker-compose.yml        # Docker Compose configuration
├── pyproject.toml            # Project dependencies and metadata
├── uv.lock                   # uv lock file
├── market_research_a2a/      # Market Research agent
│   ├── agent.py              # Agent implementation
│   ├── Dockerfile            # Docker configuration
│   └── requirements.txt      # Agent-specific requirements
├── supervisor/               # Supervisor agent implementation
│   ├── __init__.py           # Package initialization
│   ├── agent.py              # Supervisor Agent implementation
│   ├── models.py             # Model definitions
│   └── requirements.txt      # Agent-specific requirements
└── utils/                    # Utility modules
    └── models.py             # Common model definitions
```

## Running the Agent

### Using Docker Compose

To run the agent using Docker Compose:

```bash
docker-compose up
```

This will start the Market Research Agent on port 9000.

### Running Individual Agents

To run the Supervisor Agent locally:

```bash
cd supervisor
python agent.py
```

## Usage

The Supervisor Agent can coordinate with specialized agents to handle complex tasks. It automatically determines which agent is most suitable for a given task and delegates accordingly.

Example usage:

```python
from strands import Agent
from strands_tools.a2a_client import A2AClientToolProvider

# Create A2A client tool provider with known agent URLs
provider = A2AClientToolProvider(known_agent_urls=["http://localhost:9000"])

# Create agent with A2A client tools
agent = Agent(
    tools=provider.tools,
    model=your_model,
    system_prompt=your_system_prompt
)

# The agent can now discover and interact with A2A servers
response = agent("Research the market trends for electric vehicles")
print(response)
```

## Adding New Agents

To add a new specialized agent:

1. Create a new directory for your agent
2. Implement the agent using the Strands framework
3. Add a Dockerfile for containerization
4. Update docker-compose.yml to include your new agent
5. Update the Supervisor Agent's system prompt to include the new agent's capabilities

## License

- **License:** Apache 2.0 - see [LICENSE](LICENSE)
