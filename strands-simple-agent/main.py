import os
import asyncio
from strands import Agent
from models import MODELS, set_bedrock_model
from prompts import SUPERVISOR_SYSTEM_PROMPT
from haiku_agent import haiku_generator

# Initialize the Bedrock model
BEDROCK_MODEL = set_bedrock_model(MODELS["claude_3_7_sonnet"])
# Create an agent with the configured model
agent = Agent(
    model=BEDROCK_MODEL,
    system_prompt=SUPERVISOR_SYSTEM_PROMPT,
    tools=[haiku_generator],
    callback_handler=None,
)


def clear_screen():
    """Clear the terminal screen based on the OS."""
    os.system("cls" if os.name == "nt" else "clear")


async def process_streaming_response(agent, user_input):
    """Process the streaming response from the agent."""
    response_text = ""

    try:
        # Record timestamp before making the call to the agent
        # Use stream_async to get streaming events from the agent
        agent_stream = agent.stream_async(user_input)
        print("\nProcessing your request...\n")

        # Process events as they come in
        async for event in agent_stream:
            # Handle text generation events
            if "data" in event:
                # Display the text chunk immediately
                print(event["data"], end="", flush=True)
                response_text += event["data"]

            # Optionally handle tool events if needed
            elif "current_tool_use" in event:
                tool_info = event["current_tool_use"]
                tool_name = tool_info.get("name", "Unknown tool")
                # Uncomment to show tool use info in the CLI
                # print(f"\n[Using tool: {tool_name}]", end="", flush=True)

        print("\n")  # Add a newline at the end of the response

        return response_text

    except Exception as e:
        print(f"\nAn error occurred during streaming: {str(e)}")
        print("Please try again with a different request.")
        return None


async def main_async():
    """Run the async chat interface for agent."""
    # Welcome message
    clear_screen()
    print("\n==================================================")
    print("Welcome to Agent CLI Chat Interface")
    print("==================================================")
    print("You can chat with the agent who can give great response.")
    print("\nType 'exit', 'quit', or 'bye' to end the chat.")
    print("==================================================\n")

    # Main chat loop
    chat_history = []

    while True:
        # Get user input
        user_input = input("\n> ")

        # Check if user wants to exit
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("\nThank you for chatting with agent. Goodbye!")
            break

        # Skip empty inputs
        if not user_input.strip():
            continue

        # Process the streaming response
        response = await process_streaming_response(agent, user_input)
        if response:
            chat_history.append({"user": user_input, "assistant": response})


def main():
    """Run the chat interface with async support."""
    try:
        asyncio.run(main_async())
    except KeyboardInterrupt:
        print("\nProgram terminated by user. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {str(e)}")


if __name__ == "__main__":
    main()
