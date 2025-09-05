from strands.models import BedrockModel

MODELS = {
    "claude_3_7_sonnet": "us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    "claude_4_opus": "us.anthropic.claude-opus-4-20250514-v1:0",
    "claude_4_sonnet": "us.anthropic.claude-sonnet-4-20250514-v1:0"
}

def set_bedrock_model(model_id: str):
    return BedrockModel(
            model_id=model_id,
            region_name="us-east-1",  # Specify a different region than the default
            temperature=0.2,
            top_p=0.8,
            stop_sequences=["###", "END"],
        )
