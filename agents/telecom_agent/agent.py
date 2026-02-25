from google.adk.agents.llm_agent import Agent
from shared.config import MODEL
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StreamableHTTPConnectionParams,
)


root_agent = Agent(
    name="telecom_agent",

    model=MODEL,

    description="Telecom MCP orchestrator",

    instruction="""
You are a telecom fiber connection agent.

Available MCP tools:

validate_customer → validate telecom customer
create_order → create telecom order
activate_service → activate telecom service

Always use these tools when needed.

If user provides mobile number → call validate_customer

If user selects plan → call create_order

If user requests activation → call activate_service
"""
,
    tools=[
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="http://127.0.0.1:9401/mcp"
            )
        ),
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="http://127.0.0.1:9402/mcp"
            )
        ),
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="http://127.0.0.1:9403/mcp"
            )
        ),
    ],
)