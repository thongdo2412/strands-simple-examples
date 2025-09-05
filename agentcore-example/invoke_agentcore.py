import boto3
import json
import asyncio

agent_arn = "arn:aws:bedrock-agentcore:us-east-1:564693001158:runtime/strands_claude_streaming-uQwA6s8MUx"
agentcore_client = boto3.client("bedrock-agentcore", region_name="us-east-1")


async def process_stream():
    # For streaming responses, we need to handle the EventStream
    response = agentcore_client.invoke_agent_runtime(
        agentRuntimeArn=agent_arn,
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
