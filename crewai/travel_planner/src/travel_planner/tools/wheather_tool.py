from crewai_tools import tool
from datetime import datetime


@tool
def weather_tool(city: str, date: str) -> str:
    try:
        dt = datetime.strptime(date, "%Y-%m-%d")
        month = dt.month
    except Exception:
        return "Invalid date; use YYYY-MM-DD"
    if month in (12,1,2):
        return f"{city} in {date}: Winter-like; pack layers and rain-proof jacket"
    if month in (6,7,8):
        return f"{city} in {date}: Summer; expect heat and pack sunscreen"
    return f"{city} in {date}: Mild season"