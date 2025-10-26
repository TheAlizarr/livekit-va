import logging
from livekit.agents import function_tool, RunContext
import requests
from langchain_community.tools import DuckDuckGoSearchRun

@function_tool
async def get_weather(
        context: RunContext, #type: ignore
        city: str) -> str:
    """Get the current weather for a given city"""
    
    try:
        response = requests.get(f"http://wttr.in/{city}?format=3")
        if response.status_code == 200:
            logging.info(f"Weather in {city}: {response.text}")
            return response.text.scrip()
        else:
            logging.error(f"Failed to get weather data: {response.status_code}")
            return "Sorry, I couldn't fetch the weather data at the moment."
    except Exception as e:
        logging.error(f"Error occurred while fetching weather data: {e}")
        return "Sorry, I couldn't fetch the weather data at the moment."
        
@function_tool
async def search_web(
        context: RunContext, #type: ignore
        query: str) -> str:
    """Search the web for a given query and return the top result"""
    try:
        search_tool = DuckDuckGoSearchRun()
        results = search_tool.run(tool_input=query)
        logging.info(f"Search results for '{query}': {results}")
        return results
    except Exception as e:
        logging.error(f"Error occurred while searching the web: {e}")
        return "Sorry, I couldn't perform the web search at the moment."        