#!/usr/bin/env python
import sys
import warnings
import logging

from datetime import datetime

from first_crew_prj.crew import FirstCrewPrj

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

LOG_FILE = "logs.txt" 
def run():
    mode = input("Type 'run' to start crew or 'logs' to view logs: ").strip().lower()

    if mode == "run":
        run_crew()
    elif mode == "logs":
        show_logs_by_date()
    else:
        print("Invalid option. Use 'run' or 'logs'.")

def run_crew():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'AI LLMs',
        'current_year': str(datetime.now().year)
    }
    
    try:
        FirstCrewPrj().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def show_logs_by_date():
    """
    Ask for a date (YYYY-MM-DD) and print matching logs from log.txt.
    """
    date_input = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date_input, "%Y-%m-%d")  # validate format
    except ValueError:
        print("❌ Invalid date format. Use YYYY-MM-DD.")
        return

    print(f"\n📜 Logs for {date_input}:\n" + "-" * 50)
    try:
        with open(LOG_FILE, "r") as f:
            for line in f:
                if line.startswith(date_input):
                    print(line, end="")
    except FileNotFoundError:
        print("❌ Log file not found. Run the crew first.")


