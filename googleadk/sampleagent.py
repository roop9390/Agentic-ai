# # main.py
# import datetime
# from zoneinfo import ZoneInfo
# from fastapi import FastAPI
# from pydantic import BaseModel
# from google.adk import Agent
# import os
# from dotenv import load_dotenv

# load_dotenv()


# # --------- Define tools ---------
# def get_weather(city: str) -> dict:
#     """Get the current weather in a city (mock data)."""
#     if city.lower() == "new york":
#         return {"status": "success", "report": "The weather in New York is sunny with 25°C."}
#     return {"status": "error", "error_message": f"Weather for '{city}' unavailable."}

# def get_current_time(city: str) -> dict:
#     """Get the current time in a city."""
#     city_timezones = {
#         "new york": "America/New_York",
#         "london": "Europe/London",
#         "tokyo": "Asia/Tokyo",
#         "paris": "Europe/Paris"
#     }
#     if city.lower() in city_timezones:
#         tz = ZoneInfo(city_timezones[city.lower()])
#         now = datetime.datetime.now(tz)
#         return {"status": "success", "report": f"The current time in {city} is {now.strftime('%Y-%m-%d %H:%M:%S %Z')}"}
#     return {"status": "error", "error_message": f"Time info for '{city}' unavailable."}

# # --------- Create agent ---------
# root_agent = Agent(
#     name="weather_time_agent",
#     model="gemini-2.0-flash",  # you can change the model if needed
#     description="Agent that provides weather and time information.",
#     instruction="You help users with time and weather info for cities.",
#     tools=[get_weather, get_current_time],
# )

# # --------- FastAPI app ---------
# app = FastAPI(title="Weather & Time Agent API")

# class QueryRequest(BaseModel):
#     query: str

# @app.get("/")
# def root():
#     return {"message": "Weather & Time Agent is running!"}

# @app.post("/ask")
# async def ask_agent(req: QueryRequest):
#     response = root_agent.run(req.query)
#     return {"response": response}

from fastapi import FastAPI
from google.adk.agents import Agent


# Create a simple tool
def get_weather(city: str) -> str:
    """Get weather for a city (mock function)"""
    if city.lower() == "new york":
        return "Sunny, 25°C"
    return f"Weather for {city} not available"

# Create the agent
agent = Agent(
    name="simple_weather_agent",
    model="gemini-1.5-flash",
    tools=[get_weather],
    instruction="You help users get weather information."
)

# Create FastAPI app
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Simple Weather Agent API"}

@app.post("/ask")
def ask_question(question: str):
    # Use the correct method - try one of these:
    # Option 1: If available in your version
    response = agent.run_sync(question)
    
    # Option 2: If run_sync doesn't exist either
    # response = agent.invoke(question)
    
    return {"answer": response}