import os
from crewai import Agent
from .tools.web_search_tool import ddg_search_tool
from travel_planner.tools.budget_tool import budget_tool_instance  

# select LLM based on env
MODEL = "gemini/gemini-1.5-flash" if os.getenv("GEMINI_API_KEY") else "gpt-4o-mini"


research_agent = Agent(
    role="Travel Researcher",
    goal="Find flights, hotels and top activities matching user preferences and budget.",
    backstory="You are an expert travel researcher who cites sources and gives concise pros/cons.",
    llm=MODEL,
    tools=[ddg_search_tool], 
    verbose=True,
    )


budget_agent = Agent(
    role="Budget Optimizer",
    goal="Optimize travel options to fit the user's budget and produce a line-item estimate.",
    backstory="Analytical financial-minded travel planner.",
    llm=MODEL,
    tools = [budget_tool_instance],
    verbose=True,
    )


# logistics_agent = Agent(
#     role="Logistics Specialist",
#     goal="Verify travel feasibility, estimate times, and add weather/timezone notes.",
#     backstory="Logistics pro who avoids unrealistic plans.",
#     llm=MODEL,
#     verbose=True,
#     )


# coordinator_agent = Agent(
#     role="Itinerary Coordinator",
#     goal="Combine research, budget and logistics into a single user-ready itinerary and checklist.",
#     backstory="Organizes and presents plans clearly.",
#     llm=MODEL,
#     verbose=True,
#     )