async def call(session, tool, **arguments):
    result = await session.call_tool(f"claims___{tool}", arguments)
    if result.is_error:
        raise RuntimeError(result.content[0].text)
    return json.loads(result.content[0].text)
