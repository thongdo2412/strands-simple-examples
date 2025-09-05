# Strands Agent Simple CLI with Streaming Response

This repository demonstrates how to build simple agents using the [Strands Agents](https://strandsagents.com/latest/documentation/docs/) library with streaming capabilities. It provides a basic CLI chat interface where users can interact with specialized AI agents.

## Features

- **Streaming Response**: Real-time streaming of agent responses
- **Specialized Agents**: Supervisor agent that delegates to specialized tools
- **Haiku Generation Tool**: Example implementation of a specialized tool
- **Command-line Interface**: Simple interactive CLI with timing metrics
- **AWS Bedrock Integration**: Uses Claude models from Anthropic through AWS Bedrock

## Prerequisites

- [uv](https://github.com/astral-sh/uv) - The fast Python package installer and resolver
  ```bash
  # Install uv using pip
  pip install uv
  
  # Or using the recommended installation method
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

## Requirements

- Python 3.11 or higher (you can pin your python version with `uv python pin <version_number>`)
- AWS account with access to Bedrock models (Claude)
- AWS credentials configured locally

## Dependencies

The project depends on the following packages:
- `boto3>=1.40.21`: AWS SDK for Python
- `strands-agents>=1.6.0`: Core library for building Strands agents
- `strands-agents-builder>=0.1.8`: Utility for building Strands agents
- `strands-agents-tools>=0.2.5`: Tools for enhancing Strands agents

All dependencies will be automatically installed when using `uv run main.py` as described in the Usage section.

## Installation

1. Clone this repository
2. No additional installation steps are needed, as dependencies will be installed automatically when running the application

## Usage

Run the chat interface:

```bash
uv run main.py
```

This command will automatically install all dependencies specified in `pyproject.toml` and start the application.


## Configure AWS Bedrock for your agent:

To use AWS Bedrock with this agent, you need to configure your AWS credentials:

1. Create a `.env` file in the project root with the following variables:
   ```
   AWS_ACCESS_KEY_ID=your_access_key_id
   AWS_SECRET_ACCESS_KEY=your_secret_access_key
   AWS_SESSION_TOKEN=your_session_token  # If using temporary credentials
   ```

2. You can obtain these credentials from:
   - AWS IAM Console (for long-term credentials)
   - AWS STS (for temporary credentials)
   - AWS CLI using `aws sts get-session-token` or `aws sts assume-role`

3. Ensure your IAM user/role has permissions to access AWS Bedrock and the specific Claude models:
   - `bedrock:InvokeModel`
   - `bedrock:InvokeModelWithResponseStream`

4. The agent is configured to use the `us-east-1` region by default. If your Bedrock models are in a different region, modify the `region_name` parameter in `models.py`.

**Note**: Never commit your `.env` file to version control. It's included in `.gitignore` by default.

To generate haiku poems, simply enter a topic when prompted:

```
> Write a haiku about mountains
```

The supervisor agent will recognize the haiku request and delegate it to the haiku generator agent.

## Project Structure

- **main.py**: Entry point with CLI chat interface and supervisor agent setup
- **models.py**: Model configuration for AWS Bedrock
- **prompts.py**: System prompts for different agent personalities
- **haiku_agent.py**: Implementation of specialized haiku generator agent

## How It Works

The application is structured around two main agents:

1. **Supervisor Agent** (main.py): 
   - Uses Claude 3.7 Sonnet (this one is different than the haiku agent to showcase you can choose different FMs or same one)
   - Analyzes user input and routes to appropriate specialized agents
   - Coordinates responses

2. **Haiku Generator Agent** (haiku_agent.py): 
   - Uses Claude 4 Sonnet (this one is different than the haiku agent to showcase you can choose different FMs or same one)
   - Specialized in generating haikus on any topic
   - Implements the streaming capability

The agents communicate through Strands' streaming API, allowing for real-time response generation.

## Example Interaction

```
> Write a haiku about mountains

Processing your request...

I'll ask the Haiku Generator Agent to create a haiku about mountains for you.

Granite peaks reach high
Snow crowns ancient weathered stone
Silence speaks wisdom

```

## Customizing

You can extend this example by:

1. Adding new specialized agents in separate files
2. Registering them as tools in the supervisor agent
3. Creating appropriate system prompts in prompts.py

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

