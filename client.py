from http import client
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
import asyncio
from dotenv import load_dotenv
import os

load_dotenv(override=True)


api_key = os.getenv("OPENAI_API_KEY")
if api_key is not None:
	os.environ["OPENAI_API_KEY"] = api_key
else:
    raise ValueError("OPENAI_API_KEY not found in environment variables.")

async def main():
      client = MultiServerMCPClient(
            {
                  "Math":{
                        "command": "python",
                        "args": ["mathserver.py"],
                        "transport": "stdio"
                  },
                  "Weather": {
                       "url": "http://localhost:8000/mcp",
                       "transport": "streamable_http" 
                  }
            }
      )
      tools = await client.get_tools()

      model = ChatOpenAI(model="gpt-4.1-mini")
      agent = create_react_agent(
            model=model,
            tools=tools
      )

      maths_response = await agent.ainvoke({
            "messages": [
                  {
                        "role": "user",
                        "content": "calculat (2+3)*8?"
                  }
            ]
      })
      print('''********* Maths Response *********''')
      print(maths_response['messages'][-1].content)

      weather_response = await agent.ainvoke({
            
            "messages": [
                  {
                        "role": "user",
                        "content": "How is the weather in San Francisco?"
                  }
            ]
      }
      )
      print('''********* Weather Response *********''')
      print(weather_response['messages'][-1].content)

asyncio.run(main())
    