from crewai_tools import tool


@tool
def maps_tool(distance_km: float, mode: str = "car") -> str:
    speeds = {"car": 40.0, "walk": 5.0, "bike": 15.0}
    v = speeds.get(mode, 40.0)
    minutes = int(round((distance_km / v) * 60))
    return f"~{minutes} minutes by {mode} for {distance_km} km"