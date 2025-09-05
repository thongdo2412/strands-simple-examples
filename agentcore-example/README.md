# Strands Claude Streaming with AWS Bedrock AgentCore

This project demonstrates how to deploy a Strands agent using AWS Bedrock AgentCore. It implements a simple agent with streaming capabilities that can perform calculations, tell the weather, and provide the current time.

## Overview

The example showcases:

- Creating a Strands agent with Claude 3.7 Sonnet model
- Implementing custom tools (weather and time)
- Using built-in tools (calculator)
- Setting up streaming responses with AgentCore Runtime
- Deploying to AWS Bedrock AgentCore service
- Invoking the agent and handling streaming responses

## Prerequisites

- AWS account with appropriate permissions
- AWS CLI configured with your credentials
- Python 3.13+
- Required Python packages (see `requirements.txt`)
- Bedrock model access to `us.anthropic.claude-3-7-sonnet-20250219-v1:0`
- Proper IAM permissions for Bedrock AgentCore
- uv package (Python package manager)

## Project Structure

- `strands_claude_streaming.py` - Main agent implementation with tools
- `config_launch_status.py` - Script to configure and deploy agent to AWS
- `invoke_agentcore.py` - Script to invoke the deployed agent
- `delete_agentcore.py` - Script to clean up resources
- `Dockerfile` - Container definition for the agent runtime
- `.bedrock_agentcore.yaml` - AgentCore configuration file
- `requirements.txt` - Python dependencies
- `pyproject.toml` - Project metadata and dependencies

## Setup and Deployment

1. Clone this repository and navigate to the project directory

2. You could run `uv run <python_files.py>` and uv will automatically install the dependencies for you. 

Or you could follow the traditional way to create and activate a virtual environment (optional):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies (not needed if you already run `uv run <python_files.py>`):
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file with your AWS credentials:
   ```
   AWS_ACCESS_KEY_ID=your_access_key
   AWS_SECRET_ACCESS_KEY=your_secret_key
   AWS_REGION=us-east-1
   ```

5. Configure and deploy the agent to AWS Bedrock AgentCore:
   ```bash
   uv run config_launch_status.py
   ```
   This script will:
   - Configure the AgentCore runtime
   - Create necessary AWS resources (execution role, ECR repository)
   - Build and push a Docker container
   - Deploy the agent to AWS Bedrock AgentCore
   - Wait for the deployment to complete

6. Once the status shows "READY", your agent is deployed and ready to use.

## Usage

To invoke the deployed agent, use the `invoke_agentcore.py` script:

```bash
uv run invoke_agentcore.py
```

This script demonstrates how to:
- Connect to your deployed agent
- Send a sample prompt ("What is 2+1")
- Process the streaming response

You can modify the script to send different prompts or integrate it into your applications.

Example interactions:
- Math calculations: "What is 345 * 28?"
- Weather inquiries: "What's the weather like?"
- Time requests: "What time is it?"

## Cleaning Up

When you're done experimenting with the agent, you can clean up the AWS resources to avoid incurring charges:

```bash
uv run delete_agentcore.py
```

**Important**: You may need to update the `agent_id` in `delete_agentcore.py` to match your deployed agent ID.

## Customization

You can customize this example by:

1. Adding more tools to the agent in `strands_claude_streaming.py`
2. Modifying the system prompt
3. Changing the model (ensure you have access to the model you choose)
4. Implementing more sophisticated tool logic

## Additional Resources

- [Strands Documentation](https://github.com/amazon-science/strands-foundation)
- [AWS Bedrock AgentCore Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-runtime.html)
- [Claude 3.7 Sonnet Model Documentation](https://docs.anthropic.com/claude/docs/models-overview)
