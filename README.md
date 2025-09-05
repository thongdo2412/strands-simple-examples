# Strands Simple Examples: Build Advanced AI Agent Systems

This repository contains simple, practical examples demonstrating how to use the [Strands Agents](https://strandsagents.com/latest/documentation/docs/) library to build sophisticated AI agent systems with different interaction patterns and architectures. Learn how to implement streaming capabilities, agent-to-agent communication, and multi-agent collaboration with minimal code.

## Examples Included

### 1. Strands using Streaming to CLI (`strands-simple-agent/`)

This example demonstrates how to build a simple agent using Strands with streaming capabilities through a command-line interface. The agent can:

- Stream responses in real-time to the terminal
- Route requests to specialized tools (e.g., a haiku generator)
- Provide timing metrics for interactions

**Key Features:**
- Streaming response capability
- Supervisor agent architecture that delegates to specialized tools
- Command-line interface with real-time interaction
- AWS Bedrock integration with Claude models

[View Streaming CLI Example →](./strands-simple-agent/)

### 2. Strands using Agent-to-Agent (A2A) Protocol (`strands-agentic-chatbot-a2a/`)

This example demonstrates how to implement the Agent-to-Agent (A2A) protocol using Strands, creating a multi-agent system where specialized agents collaborate to solve complex problems:

- **Supervisor Agent**: A superintelligent agent that coordinates with specialized agents
- **Market Research Agent**: A specialized agent for market research tasks

**Key Features:**
- Communication between multiple independent AI agents
- Collaborative problem-solving through structured agent interactions
- Containerized deployment using Docker
- A2A client integration for seamless agent discovery and communication
- Scalable architecture for adding new specialized agents

[View A2A Protocol Example →](./strands-agentic-chatbot-a2a/)

### 3. Strands using Amazon Bedrock AgentCore (`agentcore-example/`)

This example demonstrates how to deploy a Strands agent using AWS Bedrock AgentCore. It implements a simple agent with streaming capabilities that can perform calculations, tell the weather, and provide the current time:

- **Claude Model Integration**: Uses the Claude 3.7 Sonnet model for natural language understanding
- **Custom Tools**: Implements specialized tools for weather and time queries
- **Built-in Tools**: Leverages built-in calculator functionality
- **Streaming Responses**: Configures streaming output for real-time responses
- **Cloud Deployment**: Full workflow for deploying to AWS Bedrock AgentCore service
- **Observability**: Built-in monitoring for production environments

[View AgentCore Example →](./agentcore-example/)

## Getting Started

Each example is contained in its own directory with specific instructions, dependencies, and usage information. Navigate to the respective directory and follow the README instructions to get started.

### Prerequisites

- Python 3.11+ (3.13 for A2A example)
- AWS account with Bedrock access (for Claude models)
- AWS credentials configured locally
- [uv](https://github.com/astral-sh/uv) package installer
- Docker and Docker Compose (for A2A example)

## Usage

For detailed usage instructions, refer to the README in each example directory:

- [Streaming CLI Example](./strands-simple-agent/README.md)
- [Agent-to-Agent (A2A) Protocol Example](./strands-agentic-chatbot-a2a/README.md)
- [Amazon Bedrock AgentCore Example](./agentcore-example/README.md)

## Why Use Strands for AI Agent Development?

Strands provides a powerful framework for developing AI agent systems with:

- **Flexible Agent Architecture**: Build single agents or complex multi-agent systems
- **Model Agnostic**: Works with various LLM providers including AWS Bedrock, OpenAI, and Anthropic
- **Tool Integration**: Easily extend agent capabilities with custom tools and integrations
- **A2A Communication**: Enable agents to collaborate through standardized protocols
- **Production-Ready**: Designed for enterprise-grade deployments with containerization support
- **Lightweight**: Minimal boilerplate code required to create powerful agent systems
- **Customizable**: Full control over agent behavior, tools, and communication patterns

Whether you're building a simple chatbot or a sophisticated multi-agent system for complex tasks, these examples will help you understand and implement AI agents using Strands.

## Contributing

Contributions are welcome! If you have ideas for new examples or improvements to existing ones, please open an issue or submit a pull request.

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

---

*Keywords: AI agents, Strands Agents, multi-agent systems, agent-to-agent communication, A2A protocol, AWS Bedrock, Claude AI, LLM agents, streaming AI responses, containerized AI agents, AgentCore, Python AI frameworks*
