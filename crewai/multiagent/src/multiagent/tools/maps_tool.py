# from crewai import tool

# @tool
# def maps_tool(distance_km: float, mode: str = "car") -> str:
#     """Estimate travel time for given distance and mode = car|walk|bike."""
#     speeds = {
#         "car": 35.0,  # km/h conservative urban avg
#         "walk": 4.5,
#         "bike": 15.0,
#     }
#     v = speeds.get(mode, 35.0)
#     hours = distance_km / v
#     minutes = int(round(hours * 60))
#     return f"~{minutes} minutes by {mode}"