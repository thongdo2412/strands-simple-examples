from strands import Agent, tool
from models import MODELS, set_bedrock_model
from prompts import HAIKU_SYSTEM_PROMPT

# Initialize your own Bedrock model which could be different from the one in main.py
HAIKU_BEDROCK_MODEL = set_bedrock_model(MODELS["claude_4_sonnet"])
agent = Agent(
    name="Haiku Generator Agent",
    model=HAIKU_BEDROCK_MODEL,
    system_prompt=HAIKU_SYSTEM_PROMPT,
    callback_handler=None,
)


@tool
async def haiku_generator(query: str):
    try:
        async for chunk in haiku_generator_async(query):
            yield {"data": chunk} if isinstance(chunk, str) else chunk
    except Exception as e:
        yield {"data": f"Error in haiku generator: {str(e)}"}


async def haiku_generator_async(query: str):
    try:
        agent_stream = agent.stream_async(query)
        async for event in agent_stream:
            if "data" in event:
                yield event["data"]
    except Exception as e:
        yield {"data": f"Error in haiku generator: {str(e)}"}
