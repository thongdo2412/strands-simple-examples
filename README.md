# Strands Simple Examples

This repository contains simple examples demonstrating how to use the [Strands Agents](https://strandsagents.com/latest/documentation/docs/) library with different interaction patterns.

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

### 2. Strands using A2A Protocol

This example will demonstrate how to implement the Agent-to-Agent (A2A) protocol using Strands, enabling:

- Communication between multiple independent agents
- Collaborative problem-solving through agent interactions
- Structured message passing between agents
- Coordination and delegation patterns for complex tasks

*Note: This example is coming soon.*

## Getting Started

Each example is contained in its own directory with specific instructions, dependencies, and usage information. Navigate to the respective directory and follow the README instructions to get started.

### Prerequisites

- Python 3.11 or higher
- AWS account with Bedrock access (for Claude models)
- AWS credentials configured locally
- [uv](https://github.com/astral-sh/uv) package

## Usage

For detailed usage instructions, refer to the README in each example directory:

- [Streaming CLI Example](./strands-simple-agent/README.md)
- A2A Protocol Example (coming soon)

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

