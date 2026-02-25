from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession
import asyncio
import traceback

hosts = [
    'http://127.0.0.1:9401/mcp',
    'http://127.0.0.1:9402/mcp',
    'http://127.0.0.1:9403/mcp',
]

async def probe(url):
    try:
        async with streamablehttp_client(url=url) as streams:
            read_stream, write_stream, get_session_id = streams
            session = ClientSession(read_stream, write_stream)
            await session.initialize()
            tools = await session.list_tools()
            print(url, '->', [t.name for t in tools.tools])
    except Exception as e:
        print(url, 'ERR')
        traceback.print_exc()

async def main():
    for h in hosts:
        await probe(h)

asyncio.run(main())
