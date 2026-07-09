import asyncio

from pydough_analytics.mcp.server import server


def test_mcp_tools_use_public_names():
    tools = asyncio.run(server.list_tools())
    tool_names = {tool.name for tool in tools}

    assert {
        "init_metadata",
        "open_session",
        "close_session",
        "ask",
        "schema_markdown",
        "list_sessions",
    }.issubset(tool_names)
    assert not any(name.endswith("_impl") for name in tool_names)
