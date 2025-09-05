import boto3

# Use with care

region = "us-east-1"  # or any other region
agent_id = "enter-your-agent-id"

agentcore_control_client = boto3.client("bedrock-agentcore-control", region_name=region)
ecr_client = boto3.client("ecr", region_name=region)

runtime_delete_response = agentcore_control_client.delete_agent_runtime(
    agentRuntimeId=agent_id,
)

response = ecr_client.delete_repository(
    repositoryName="bedrock-agentcore-main", force=True
)
