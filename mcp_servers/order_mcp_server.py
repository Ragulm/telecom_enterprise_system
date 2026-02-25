from mcp.server.fastmcp import FastMCP
import requests
from shared.config import ORDER_API


mcp = FastMCP("order", host="127.0.0.1", port=9402)


@mcp.tool()
def create_order(customer_id: str, plan: str):

    print("Order MCP called")

    try:
        response = requests.post(
            f"{ORDER_API}/create_order",
            params={
                "customer_id": customer_id,
                "plan": plan
            },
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

    print("Order MCP Server started")
    # Run as an HTTP-accessible MCP server so it can be started independently
    # and agents or other services can connect over HTTP.
    mcp.run(transport="streamable-http")