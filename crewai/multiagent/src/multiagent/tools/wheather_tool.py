# from datetime import datetime


# @tool
# def weather_tool(city: str, date: str) -> str:
#     """Heuristic weather forecast by city and date (YYYY-MM-DD)."""
#     try:
#         dt = datetime.strptime(date, "%Y-%m-%d")
#         month = dt.month
#     except Exception:
#         return "Invalid date format; expected YYYY-MM-DD"

#     if month in (12, 1, 2):
#         season = "winter"
#         conditions = "cool to cold; chance of rain in coastal cities"
#     elif month in (3, 4, 5):
#         season = "spring"
#         conditions = "mild; scattered showers possible"
#     elif month in (6, 7, 8):
#         season = "summer"
#         conditions = "warm to hot; plan shade and hydration"
#     else:
#         season = "fall"
#         conditions = "pleasant; occasional rain; early sunsets"

#     return f"Season: {season}. Likely conditions for {city} around {date}: {conditions}."
