#!/usr/bin/env python
import sys
import warnings
from dotenv import load_dotenv
from datetime import datetime

from travel_planner.crew import TravelPlannerCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

# def run():
#     """
#     Run the crew.
#     """
#     inputs = {
#         'topic': 'AI LLMs',
#         'current_year': str(datetime.now().year)
#     }
    
#     try:
#         TravelPlanner().crew().kickoff(inputs=inputs)
#     except Exception as e:
#         raise Exception(f"An error occurred while running the crew: {e}")

def run():
    """
    Run the smart travel planner crew.
    """
    # Example input; change as needed for test cases
    inputs = {
        "origin": "New York, USA",
        "destination": "Paris, France",
        "start_date": "2025-10-10",
        "end_date": "2025-10-16",
        "budget": 2000,        # USD
        "preferences": ["art", "food"],
        "guests": 1,
    }

    print("\n🚀 Running Travel Planner Crew...\n")

    try:
        crew_instance = TravelPlannerCrew().crew()
        result = crew_instance.kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

    print("\n\n===== FINAL ITINERARY =====\n")
    print(result)

if __name__ == "__main__":
    run()

# def train():
#     """
#     Train the crew for a given number of iterations.
#     """
#     inputs = {
#         "topic": "AI LLMs",
#         'current_year': str(datetime.now().year)
#     }
#     try:
#         TravelPlanner().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while training the crew: {e}")

# def replay():
#     """
#     Replay the crew execution from a specific task.
#     """
#     try:
#         TravelPlanner().crew().replay(task_id=sys.argv[1])

#     except Exception as e:
#         raise Exception(f"An error occurred while replaying the crew: {e}")

# def test():
#     """
#     Test the crew execution and returns the results.
#     """
#     inputs = {
#         "topic": "AI LLMs",
#         "current_year": str(datetime.now().year)
#     }
    
#     try:
#         TravelPlanner().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while testing the crew: {e}")
