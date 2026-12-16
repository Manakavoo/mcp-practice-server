from langchain_mcp_adapters.client import MultiServerMCPClient # type: ignore
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq # type: ignore

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client=MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["mathserver.py"], ## Ensure correct absolute path
                "transport":"stdio",
            
            },
            "weather": {
                "url": "http://localhost:8000/mcp",  # Ensure server is running here
                "transport": "streamable_http",
            }

        }
    )

    import os
    os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

    tools=await client.get_tools()
    model=ChatGroq(model="gemma2-9b-it")
    agent=create_react_agent(
        model,tools
    )

    order_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's my orders...?"}]}
    )

    print("Math response:", order_response['messages'][-1].content)

    # weather_response = await agent.ainvoke(
    #     {"messages": [{"role": "user", "content": "what is the weather in California?"}]}
    # )
    # print("Weather response:", weather_response['messages'][-1].content)

asyncio.run(main())

