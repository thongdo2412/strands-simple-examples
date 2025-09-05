import logging
from strands.models import BedrockModel
from strands import Agent
from strands.multiagent.a2a import A2AServer

# Enables Strands debug log level
logging.getLogger("strands").setLevel(logging.DEBUG)

# Sets the logging format and streams logs to stderr
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()]
)

# Create a Bedrock model instance
bedrock_model = BedrockModel(
    model_id="us.anthropic.claude-opus-4-20250514-v1:0",
    temperature=0.3,
    top_p=0.9,   
)

# Create a Strands agent
agent = Agent(
    name="Market Research Agent",
    description="A market research agent that can perform research on market.",
    callback_handler=None
)

# Create A2A server (streaming enabled by default)
# Use host="0.0.0.0" to allow connections from outside the container
a2a_server = A2AServer(agent=agent, host="0.0.0.0", port=9000)

# Start the server
a2a_server.serve()
