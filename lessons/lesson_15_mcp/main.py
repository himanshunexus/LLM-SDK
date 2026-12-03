"""Bridge MCP-discovered tools to Gemini function calling."""

import asyncio
import sys

from google.genai import types
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from lessons.common import MODEL, create_client


async def run() -> None:
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "lessons.lesson_15_mcp.server"],
    )
    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            mcp_tools = await session.list_tools()
            declarations = [
                types.FunctionDeclaration(
                    name=item.name,
                    description=item.description or "MCP tool",
                    parameters_json_schema=item.inputSchema,
                )
                for item in mcp_tools.tools
            ]
            tool = types.Tool(function_declarations=declarations)
            client = create_client()
            contents = [types.Content(role="user", parts=[types.Part.from_text(text="Use the add tool to calculate 23 + 19, then explain the result.")])]
            response = client.models.generate_content(model=MODEL, contents=contents, config={"tools": [tool]})

            if response.function_calls:
                contents.append(response.candidates[0].content)
                result_parts = []
                for call in response.function_calls:
                    result = await session.call_tool(call.name, arguments=dict(call.args or {}))
                    payload = {
                        "content": [getattr(part, "text", "") for part in result.content],
                        "isError": result.isError,
                    }
                    result_parts.append(types.Part.from_function_response(name=call.name, response=payload))
                # Gemini's generateContent endpoint accepts only user/model roles.
                # A function result is sent as a user content part.
                contents.append(types.Content(role="user", parts=result_parts))
                response = client.models.generate_content(model=MODEL, contents=contents, config={"tools": [tool]})

            print(response.text or "No final answer was returned.")


if __name__ == "__main__":
    asyncio.run(run())
