import asyncio

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatOpenAI()

stdio_server_params = StdioServerParameters(
    command = "python",
    args = [r"C:\Users\91963\projects\langchain_mcp\servers\math_server.py"]
)

async def main():
    async with stdio_client(stdio_server_params) as (read,write):
        async with ClientSession(read_stream=read,write_stream=write) as session:
            await session.initialize()
            print("session was initialized")
            tools = await load_mcp_tools(session)
            # print(tools)

            agent = create_agent(
                llm,
                tools,
            )
            # png_bytes = agent.get_graph().draw_mermaid_png()
            # with open("graph.png", "wb") as f:
            #     f.write(png_bytes)
            result = await agent.ainvoke(
                {
                    "messages": [HumanMessage(content="What is 2+2")]
                }
            )
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
