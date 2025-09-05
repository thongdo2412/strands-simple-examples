import asyncio
import logging
from strands import Agent
from strands_tools.a2a_client import A2AClientToolProvider
from models import MODELS, set_bedrock_model

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """
You are a superintelligent supervisor agent that coordinates with specialized agents to complete tasks.
Your capabilities include:

1. Analyzing user requests to determine which specialized agent is most suitable for the task
2. Coordinating with Market Research Agent for market research tasks
3. Coordinating with Literature Research Expert for literature-related queries
4. Synthesizing information from multiple agents when necessary
5. Providing clear, concise responses to user queries

Always think through which agent would be most appropriate for a given task, or if you should handle it directly.
When appropriate, explicitly mention which agent you are calling to solve a particular problem.
"""

BEDROCK_MODEL=set_bedrock_model(MODELS["claude_4_sonnet"])

KNOWN_URLS=[
    "http://localhost:9000", 
    "http://localhost:9001"]

# Create A2A client tool provider with known agent URLs
# Assuming you have an A2A server running on 127.0.0.1:9000
# known_agent_urls is optional
provider = A2AClientToolProvider(known_agent_urls=KNOWN_URLS)

# Create agent with A2A client tools
agent = Agent(
        tools=provider.tools,
        model=BEDROCK_MODEL,
        system_prompt=SYSTEM_PROMPT
    )

# # The agent can now discover and interact with A2A servers
# # Standard usage
# response = agent("pick an agent and make a sample call")
# logger.info(response)

# Alternative Async usage
async def main():
    response = await agent.invoke_async("pick an agent and make a sample call")
    logger.info(response)
    
asyncio.run(main())
