from mcp.server.fastmcp import FastMCP
import requests
from shared.config import CRM_API


mcp = FastMCP("crm", host="127.0.0.1", port=9401)


@mcp.tool()
def validate_customer(mobile: str):
    print("CRM MCP called:", mobile)

    try:
        response = requests.post(
            f"{CRM_API}/validate_customer",
            params={"mobile": mobile},
            timeout=5,
        )
        response.raise_for_status()
        try:
            return response.json()
        except ValueError:
            # Non-JSON body — return safe error payload
            return {"error": "non-json-response", "text": response.text}
    except Exception as e:
        return {"error": "request-failed", "detail": str(e)}


if __name__ == "__main__":
    print("CRM MCP Server started")
    # Run as an HTTP-accessible MCP server so it can be started independently
    # and agents or other services can connect over HTTP.
    mcp.run(transport="streamable-http")