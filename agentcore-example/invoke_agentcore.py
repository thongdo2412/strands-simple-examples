import asyncio
import boto3
import json
from bedrock_agentcore_starter_toolkit import Runtime
from boto3.session import Session


boto_session = Session()
region = boto_session.region_name
agentcore_runtime = Runtime()
agentcore_client = boto3.client("bedrock-agentcore", region_name=region)


def get_agent_runtime_arn():
    # configure local agentcore
    agentcore_runtime.configure(
        entrypoint="strands_claude_streaming.py",
        auto_create_execution_role=True,
        auto_create_ecr=True,
        requirements_file="requirements.txt",
        region=region,
        agent_name="strands_claude_streaming",
    )
    status_response = agentcore_runtime.status()

    return status_response.endpoint["agentRuntimeArn"]


async def process_stream():
    # get agent runtime arn
    agent_runtime_arn = get_agent_runtime_arn()
    # For streaming responses, we need to handle the EventStream
    response = agentcore_client.invoke_agent_runtime(
        agentRuntimeArn=agent_runtime_arn,
        qualifier="DEFAULT",
        payload=json.dumps({"prompt": "What is 2+1"}),
    )

    """Process a streaming response from the Bedrock Agent Runtime."""
    # Check if the response is streaming
    if "text/event-stream" in response.get("contentType", ""):
        print("Processing streaming response from Bedrock Agent Runtime:")
        try:
            # Stream the content chunk by chunk
            for chunk in response["response"].iter_chunks():
                if chunk:
                    chunk = chunk.decode("utf-8")
                    if chunk.startswith("data: "):
                        data = chunk[6:].replace('"', "")
                        cleaned_data = data.replace('"', "").replace("data: ", "")
                        # Split the data into words and print them individually
                        words = cleaned_data.split()
                        for word in words:
                            print(word, end=" ", flush=True)

        except Exception as e:
            print(f"Error processing stream: {e}")
    else:
        print("Response is not in streaming format")

    return ""


async def main():
    await process_stream()


if __name__ == "__main__":
    asyncio.run(main())
