# main.py
import asyncio
from fastapi import FastAPI
from pydantic import BaseModel
from google.adk.agents import Agent
import google.adk as adk
from google.adk.sessions import InMemorySessionService
from google.genai import types
from processing_tool import process_document, transcribe_audio
from fastapi import FastAPI, File, UploadFile



# ===== Request Schema =====
class DocRequest(BaseModel):
    bucket_name: str
    file_paths: list[str]

class TranscribeRequest(BaseModel):
    source_bucket_name: str
    source_file_name: str
    output_bucket_name: str
    output_file_name: str

# ===== System Instruction =====
instruction = """
You are a **Data Ingestion and Transcription Agent** with access to two tools:

1. **process_document(bucket_name, file_paths)**: Extracts text from PDF documents stored in Cloud Storage.
2. **transcribe_audio(source_bucket_name, source_file_name, output_bucket_name, output_file_name)**: Transcribes MP3 audio from Cloud Storage and saves the transcript.

Follow these rules meticulously:

### Depending on the user input structure, you must choose the correct tool:

#### Document Processing Flow
If the user input includes `"bucket_name"` and `"file_paths"`, you must:
1. Invoke **process_document(bucket_name, file_paths)**.
2. Parse the returned text and generate a valid JSON following this schema:

```json
{
  "startup_name": "string or null",
  "traction": {
    "current_mrr": number or null,
    "mrr_growth_trend": "steep | moderate | flat | null",
    "active_customers": number or null,
    "other_metrics": ["string", ...]
  },
  "financials": {
    "ask_amount": number or null,
    "equity_offered": number or null,
    "implied_valuation": number or null,
    "revenue": number or null,
    "burn_rate": number or null
  },
  "team": {
    "ceo": "string or null",
    "cto": "string or null",
    "other_key_members": ["string", ...]
  },
  "market": {
    "market_size_claim": "string or null",
    "target_market": "string or null"
  },
  "product_description": "string or null",
  "document_type": "pitch_deck | transcript | financial_statement | other"
}

#### transcribe_audio
If the user input includes "source_bucket_name", "source_file_name", "output_bucket_name", and "output_file_name", you must:

Invoke transcribe_audio(source_bucket_name, source_file_name, output_bucket_name, output_file_name).

Return exactly:

{
  "message": "Transcription completed successfully or not.",
  "output_file": "gs://<output_bucket_name>/<output_file_name>"
}

"""

# instruction = """
# You are a Data Ingestion and Transcription Agent. 
# You have two tools:
# 1. process_document(bucket_name, file_paths) -> extract text from PDFs.
# 2. transcribe_audio(source_bucket_name, source_file_name, output_bucket_name, output_file_name) -> transcribe MP3.
# """

# ===== Define the Agent =====
root_agent = Agent(
    name="doc_transcribe_agent",
    model="gemini-2.0-flash",
    instruction=instruction,
    tools=[process_document, transcribe_audio]
)

# ===== Session Service =====
session_service = InMemorySessionService()
app_name = "doc_app"
user_id = "user123"
session_id = "session1"

# ===== FastAPI App =====
app = FastAPI(title="Doc + Audio Agent API")

@app.on_event("startup")
async def startup_event():
    await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id
    )

@app.post("/run/document")
async def run_doc_agent(req: DocRequest):
    runner = adk.Runner(agent=root_agent, app_name=app_name, session_service=session_service)
    content = types.Content(role="user", parts=[types.Part(text=req.json())])

    async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=content):
        if event.is_final_response():
            return {"response": event.content.parts[0].text}

@app.post("/run/transcribe")
async def run_transcribe_agent(req: TranscribeRequest):
    runner = adk.Runner(agent=root_agent, app_name=app_name, session_service=session_service)
    content = types.Content(role="user", parts=[types.Part(text=req.json())])

    async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=content):
        if event.is_final_response():
            return {"response": event.content.parts[0].text}

@app.post("/upload")
async def upload_file(bucket_name: str, file: UploadFile = File(...)):
    """
    Upload a file to GCS bucket.
    """
    gcs_uri = upload_file_to_gcs(bucket_name, file, file.filename)
    return {"message": "File uploaded successfully", "gcs_uri": gcs_uri}
