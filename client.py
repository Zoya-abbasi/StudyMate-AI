
import os
import langchain_mcp_adapters.sessions as sessions
from langchain_mcp_adapters.client import MultiServerMCPClient

mcp_error_log = open(os.devnull, "w")

original_stdio_client = sessions.stdio_client

def colab_stdio_client(server_params, **kwargs):
    kwargs["errlog"] = mcp_error_log
    return original_stdio_client(server_params, **kwargs)

sessions.stdio_client = colab_stdio_client


async def load_mcp_tools():
    client = MultiServerMCPClient({
        "studymate": {
            "command": "python",
            "args": ["server.py"],
            "transport": "stdio"
        }
    })

    tools = await client.get_tools()
    return client, tools
