"""Connects the agent with the tools of an MCP server."""

from mcp import Client


class Toolbox:
    def __init__(self, mcp_client: Client):
        self.mcp_client = mcp_client

    async def definitions(self) -> list[dict]:
        """Return the tools in the format the Anthropic API expects."""
        result = await self.mcp_client.list_tools()
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.input_schema,
            }
            for tool in result.tools
        ]

    async def call(self, name: str, arguments: dict) -> tuple[str, bool]:
        """Run a tool and return its text and whether it failed.

        A failure does not raise an exception: its message goes back to the
        model, which can correct itself and try again.
        """
        try:
            result = await self.mcp_client.call_tool(name, arguments)
        except Exception as error:
            return f"The tool failed: {error}", True
        content = "\n".join(block.text for block in result.content)
        return content, bool(result.is_error)
