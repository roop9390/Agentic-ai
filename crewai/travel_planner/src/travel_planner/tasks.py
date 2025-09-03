from crewai import Task
from .tools.web_search_tool import ddg_search_tool
from .tools.scrape_tool import scrape_tool

# from .tools.weather_tool import weather_tool
# from .tools.maps_tool import maps_tool


# research_task = Task(
#     description="Given destination and dates, find 3 flight options, 3 hotel options, and 5 top activities with links and short pros/cons.",
#     tools=[ddg_search_tool, scrape_tool],
# )


budget_task = Task(
    description="Produce a budget summary with flight, accommodation, daily spend estimates.",
    
)


# logistics_task = Task(
#     description="Check travel time feasibility, local weather during trip dates, and provide warnings.",
#     tools=[weather_tool, maps_tool],
# )


consolidate_task = Task(
    description="Combine all outputs into a final itinerary with checklists and next steps.",
)