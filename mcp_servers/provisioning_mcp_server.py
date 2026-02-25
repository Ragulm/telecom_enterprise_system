from mcp.server.fastmcp import FastMCP
import requests
from shared.config import PROVISION_API


mcp = FastMCP("provision", host="127.0.0.1", port=9403)


@mcp.tool()
def activate_service(order_id: str):

    print("Provision MCP called")

    try:
        response = requests.post(
            f"{PROVISION_API}/activate_service",
            params={"order_id": order_id},
            timeout=5,
        )
        response.raise_for_status()
        try:
            return response.json()
        except ValueError:
            return {"error": "non-json-response", "text": response.text}
    except Exception as e:
        return {"error": "request-failed", "detail": str(e)}


if __name__ == "__main__":

    print("Provision MCP Server started")
    # Run as an HTTP-accessible MCP server so it can be started independently
    # and agents or other services can connect over HTTP.
    mcp.run(transport="streamable-http")