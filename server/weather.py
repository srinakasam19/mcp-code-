from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

# 🔹 Create an MCP server named "weather"
# This server will expose tools that AI agents can call
mcp = FastMCP("weather")

# 🔹 Base URL for US National Weather Service API
NWS_API_BASE = "https://api.weather.gov"

# 🔹 User-Agent header (required by many APIs for identification)
USER_AGENT = "weather-app/1.0"


# 🔹 Function to make async HTTP request to weather API
async def make_nws_request(url: str) -> dict[str, Any] | None:
    """
    Sends a GET request to the given URL and returns JSON response.
    Returns None if request fails.
    """
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/geo+json"
    }

    # Async HTTP client
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()  # Raise error if status not 200
            return response.json()
        except Exception:
            # If any error occurs (network/API/etc), return None
            return None


# 🔹 Helper function to format each alert into readable text
def format_alert(feature: dict) -> str:
    """
    Converts raw alert data into human-readable format.
    """
    props = feature["properties"]

    return f"""
        Event: {props.get('event', 'Unknown')}
        Area: {props.get('areaDesc', 'Unknown')}
        Severity: {props.get('severity', 'Unknown')}
        Description: {props.get('description', 'No description available')}
        Instructions: {props.get('instruction', 'No specific instructions provided')}
    """


# 🔹 MCP TOOL (this is the most important part)
# This function becomes callable by AI agents
@mcp.tool()
async def get_alerts(state: str) -> str:
    """
    Get weather alerts for a US state.

    Args:
        state: Two-letter US state code (e.g. CA, NY)
    """

    # 🔹 Build API URL dynamically
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"

    # 🔹 Call external weather API
    data = await make_nws_request(url)

    # 🔹 Handle error cases
    if not data or "features" not in data:
        return "Unable to fetch alerts or no alerts found."

    if not data["features"]:
        return "No active alerts for this state."

    # 🔹 Format all alerts nicely
    alerts = [format_alert(feature) for feature in data["features"]]

    # 🔹 Return combined result
    return "\n---\n".join(alerts)


# 🔹 MCP RESOURCE (less commonly used than tools)
# Allows accessing data via URI-like pattern
@mcp.resource("echo://{message}")
def echo_resource(message: str) -> str:
    """
    Simple test resource that echoes a message.
    """
    return f"Resource echo: {message}"


# 🔹 Start the MCP server
if __name__ == "__main__":
    mcp.run()


#“In weather.py, we created an MCP server named weather. Inside it, we defined a tool (get_alerts) that makes an HTTP request to an external weather 
#API and returns formatted results. The MCP tool decorator is used so that an AI agent can call this function automatically.”

#“We created an MCP server that exposes a tool using @mcp.tool(). This tool internally makes an HTTP request to an external weather API. When a user asks a question, 
#the AI agent automatically calls this tool via MCP, retrieves the data, and returns the result.”