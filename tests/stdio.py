"""Smoke-test discovery with no provider requests or user configuration."""

import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def discover():
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_server_git_cz"],
        env={
            "LLM_PROVIDER": "deepseek",
            "DEEPSEEK_API_KEY": "offline-test",
            "PYTHON_DOTENV_DISABLED": "1",
        },
    )
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert "generate_commit_message" in {tool.name for tool in tools.tools}


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(discover(), timeout=30))
