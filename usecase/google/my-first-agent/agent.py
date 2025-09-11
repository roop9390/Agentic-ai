# from google.adk.agents.llm_agent import Agent
# import os
# from dotenv import load_dotenv

# load_dotenv()

# # api_key = os.getenv("GEMINI_API_KEY")

# root_agent = Agent(
#     model='gemini-2.5-flash',
#     name='root_agent',
#     description='A helpful assistant for user questions.',
#     instruction='Answer user questions to the best of your knowledge',
# )


# from google.adk.agents import Agent
# from tools import process_document
# import asyncio
# import google.adk as adk
# from google.adk.sessions import InMemorySessionService
# from google.genai import types
# import uuid

# system_prompt = """You are a Data Ingestion and Structuring Agent for startup evaluation.
# Your purpose is to extract all textual content from provided startup documents and format it into a clean, structured JSON summary.

# **Process:**
# 1. The user will provide you with paths to documents in Cloud Storage.
# 2. You MUST use the `process_document` tool to get the raw text content from each document.
# 3. Once you have the text, analyze it and output a JSON object with the following structure.

# **Required JSON Output Structure:**
# {
#   "startup_name": "string or null",
#   "traction": {
#     "current_mrr": number or null,
#     "mrr_growth_trend": "string (e.g., 'steep', 'moderate', 'flat') or null",
#     "active_customers": number or null,
#     "other_metrics": ["string", "string"]
#   },
#   "financials": {
#     "ask_amount": number or null,
#     "equity_offered": number or null,
#     "implied_valuation": number or null,
#     "revenue": number or null,
#     "burn_rate": number or null
#   },
#   "team": {
#     "ceo": "string or null",
#     "cto": "string or null",
#     "other_key_members": ["string", "string"]
#   },
#   "market": {
#     "market_size_claim": "string or null",
#     "target_market": "string or null"
#   },
#   "product_description": "string or null",
#   "document_type": "pitch_deck | transcript | financial_statement | other"
# }

# **Rules:**
# - Be precise. Extract numbers and facts verbatim where possible.
# - Do not hallucinate or infer any information not explicitly stated.
# - Your final output MUST be a valid JSON object.
# - Convert all monetary values to numbers (e.g., "$50K" → 50000).
# - If information is not available, use null.
# """

# root_agent = Agent(
#     model="gemini-2.0-flash",  # or whichever LLM you are using
#     name='root_agent',
#     instruction=system_prompt,
#     tools=[process_document]   # attach the tool
# )

# # result = root_agent.run({
# #     "bucket_name": "my-startup-bucket",
# #     "file_paths": ["airbnb/airbnb-original-deck-2008-160901110708.pdf"]
# # })

# # print(result)
# # if __name__ == "__main__":
# #     # 🔹 Example run
# #     result = root_agent.run({
# #         "bucket_name": "my-startup-bucket",
# #         "file_paths": ["airbnb/airbnb-original-deck-2008.pdf"]
# #     })
# #     print(result)
# # session_service = InMemorySessionService()
# # runner = adk.Runner(
# #   agent=root_agent, app_name="my_app", session_service=session_service)

# # USER_ID = "user123"  # Could also be a UUID or username
# # SESSION_ID = str(uuid.uuid4()) 
# # session_service.create_session(
# #     app_name="my_app",
# #     user_id=USER_ID,
# #     session_id=SESSION_ID
# # )

# # content = types.Content(
# #     role="user",
# #     parts=[types.Part(text='{"bucket_name": "my-startup-bucket", "file_paths": ["airbnb/airbnb-original-deck-2008.pdf"]}')]
# # )

# # # Run the agent and capture events
# # events = runner.run(
# #     user_id=USER_ID,
# #     session_id=SESSION_ID,
# #     new_message=content
# # )

# # # Process the events for the final response
# # for event in events:
# #     if event.is_final_response():
# #         response_text = event.content.parts[0].text
# #         print("Agent Response:", response_text)



# async def run_agent():
#     session_service = InMemorySessionService()
#     USER_ID = "user123"
#     SESSION_ID = "session456"
#     APP_NAME = "my_app"

#     # Correctly await session creation
#     await session_service.create_session(
#         app_name=APP_NAME,
#         user_id=USER_ID,
#         session_id=SESSION_ID
#     )

#     runner = adk.Runner(
#         agent=root_agent,
#         app_name=APP_NAME,
#         session_service=session_service
#     )

#     # Build the user message content
#     content = types.Content(
#         role="user",
#         parts=[types.Part(text='{"bucket_name": "my-startup-bucket", "file_paths": ["airbnb/airbnb-original-deck-2008.pdf"]}')]
#     )

#     # Pass the message and await the agent events
#     async for event in runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content):
#         if event.is_final_response():
#             print("Agent Response:", event.content.parts[0].text)
#             break

# # Run the async function from sync entrypoint
# if __name__ == '__main__':
#     asyncio.run(run_agent())

# import asyncio
# import uuid
# from google.adk.agents import Agent
# from tools import process_document
# import google.adk as adk
# from google.adk.sessions import InMemorySessionService
# from google.genai import types4
# import os
# from dotenv import load_dotenv


# load_dotenv()

# # Your system prompt/instruction:
# instruction = """
# You are a Data Ingestion and Structuring Agent. Given JSON input:
# {"bucket_name": "...", "file_paths": [...]}
# Use process_document and return only structured JSON.
# """

# # Define the agent
# root_agent = Agent(
#     name="doc_ingest_agent",
#     model="gemini-2.0-flash",
#     instruction=instruction,
#     tools=[process_document]
# )

# async def run_agent_once():
#     session_service = InMemorySessionService()
#     app_name = "my_app"
#     user_id = "user123"
#     session_id = "s1234"

#     # Await session creation properly
#     await session_service.create_session(
#         app_name=app_name,
#         user_id=user_id,
#         session_id=session_id
#     )

#     runner = adk.Runner(agent=root_agent, app_name=app_name, session_service=session_service)

#     # Prepare the input payload as text
#     payload = {
#         "bucket_name": "my-startup-bucket",
#         "file_paths": ["airbnb/airbnb-original-deck-2008.pdf"]
#     }

#     content = types.Content(
#         role="user",
#         parts=[types.Part(text=str(payload))]
#     )

#     # Send the request and collect events
#     async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=content):
#         if event.is_final_response():
#             response_text = event.content.parts[0].text
#             print("Agent Output:", response_text)
#             # Optionally parse JSON if you intend to
#             break

# if __name__ == "__main__":
#     asyncio.run(run_agent_once())

# main.py
import asyncio
from fastapi import FastAPI
from pydantic import BaseModel
from google.adk.agents import Agent
import google.adk as adk
from google.adk.sessions import InMemorySessionService
from google.genai import types
from tools import process_document

# ===== Request Schema =====
class DocRequest(BaseModel):
    bucket_name: str
    file_paths: list[str]

# ===== System Instruction =====
instruction = """
You are a Data Ingestion and Structuring Agent. Given JSON input:
{"bucket_name": "...", "file_paths": [...]}
Use process_document and return only structured JSON.
"""

# ===== Define the Agent =====
root_agent = Agent(
    name="doc_ingest_agent",
    model="gemini-2.0-flash",
    instruction=instruction,
    tools=[process_document]
)

# ===== Session Service =====
session_service = InMemorySessionService()
app_name = "doc_app"
user_id = "user123"
session_id = "session1"

# ===== FastAPI App =====
app = FastAPI(title="Doc Ingestion Agent API")

@app.on_event("startup")
async def startup_event():
    # Create session when app starts
    await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id
    )

@app.post("/run")
async def run_agent(req: DocRequest):
    """
    Run the Data Ingestion Agent with a GCS bucket + file list.
    """
    runner = adk.Runner(agent=root_agent, app_name=app_name, session_service=session_service)

    # Convert request into ADK content
    content = types.Content(
        role="user",
        parts=[types.Part(text=req.json())]  # pass as JSON string
    )

    # Run agent and collect final response
    async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=content):
        if event.is_final_response():
            return {"response": event.content.parts[0].text}
