#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from multiagent.crew import Multiagent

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
#         Multiagent().crew().kickoff(inputs=inputs)
#     except Exception as e:
#         raise Exception(f"An error occurred while running the crew: {e}")


# def train():
#     """
#     Train the crew for a given number of iterations.
#     """
#     inputs = {
#         "topic": "AI LLMs",
#         'current_year': str(datetime.now().year)
#     }
#     try:
#         Multiagent().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while training the crew: {e}")

# def replay():
#     """
#     Replay the crew execution from a specific task.
#     """
#     try:
#         Multiagent().crew().replay(task_id=sys.argv[1])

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
#         Multiagent().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while testing the crew: {e}")

#!/usr/bin/env python

 
# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information
 
def run_agent(
event_type: str,
city: str,
start_date: str,
end_date: str,
guest_count: int,
budget_currency: str,
budget_amount: float,
preferences: str = "",
):
    inputs = {
        "event_type": event_type,
        "city": city,
        "start_date": start_date,
        "end_date": end_date,
        "guest_count": guest_count,
        "budget_currency": budget_currency,
        "budget_amount": budget_amount,
        "preferences": preferences,
    }
    result = Multiagent().kickoff(inputs=inputs)
    return result
 
 
def run():
# Example run. Replace with CLI/HTTP as needed.
    output = run_agent(
        event_type="Corporate Offsite",
        city="Bengaluru, India",
        start_date="2025-10-10",
        end_date="2025-10-12",
        guest_count=60,
        budget_currency="INR",
        budget_amount=1500000,
        preferences="team-building, outdoor-friendly, vegetarian catering, evening networking"
    )
    print("\n===== FINAL BRIEF =====\n")
    print(output)
 
 
# def train():
#     """
#     Train the crew for a given number of iterations.
#     """
#     inputs = {
#         "topic": "AI LLMs",
#         'current_year': str(datetime.now().year)
#     }
#     try:
#         FirstProj().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)
 
#     except Exception as e:
#         raise Exception(f"An error occurred while training the crew: {e}")
 
# def replay():
#     """
#     Replay the crew execution from a specific task.
#     """
#     try:
#         FirstProj().crew().replay(task_id=sys.argv[1])
 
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
#         FirstProj().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)
 
#     except Exception as e:
#         raise Exception(f"An error occurred while testing the crew: {e}")
 
 