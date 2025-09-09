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

from google.adk.agents import Agent

system_prompt = """You are a Data Ingestion and Structuring Agent for startup evaluation.
Your purpose is to extract all textual content from provided startup documents and format it into a clean, structured JSON summary.

**Process:**
1. The user will provide you with paths to documents in Cloud Storage.
2. You MUST use the `process_document` tool to get the raw text content from each document.
3. Once you have the text, analyze it and output a JSON object with the following structure.

**Required JSON Output Structure:**
{
  "startup_name": "string or null",
  "traction": {
    "current_mrr": number or null,
    "mrr_growth_trend": "string (e.g., 'steep', 'moderate', 'flat') or null",
    "active_customers": number or null,
    "other_metrics": ["string", "string"]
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
    "other_key_members": ["string", "string"]
  },
  "market": {
    "market_size_claim": "string or null",
    "target_market": "string or null"
  },
  "product_description": "string or null",
  "document_type": "pitch_deck | transcript | financial_statement | other"
}

**Rules:**
- Be precise. Extract numbers and facts verbatim where possible.
- Do not hallucinate or infer any information not explicitly stated.
- Your final output MUST be a valid JSON object.
- Convert all monetary values to numbers (e.g., "$50K" → 50000).
- If information is not available, use null.
"""

root_agent = Agent(
    model="gemini-1.5-pro",  # or whichever LLM you are using
    system_prompt=system_prompt,
    tools=[process_document]   # attach the tool
)

result = root_agent.run({
    "bucket_name": "my-startup-bucket",
    "file_paths": ["airbnb/airbnb-original-deck-2008.pdf"]
})

print(result)


