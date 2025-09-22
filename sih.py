# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel
# from google import genai
# from google.genai import types
# from prompt import prompt

# # Initialize Gemini client
# client = genai.Client(api_key="AIzaSyDRlXLDuZjxoRo-oLY_Gijclv06daIxPdQ")

# # Initialize FastAPI app
# app = FastAPI(title="Career Advisor API", version="1.0")

# # Enable CORS for all origins
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],        # Allow all origins
#     allow_credentials=True,
#     allow_methods=["*"],        # Allow all HTTP methods
#     allow_headers=["*"],        # Allow all headers
# )

# # Request body schema
# class Query(BaseModel):
#     query: str

# # System instruction (career advisor prompt)
# career_prompt = prompt
# # API endpoint
# @app.post("/ask")
# def ask_career_advisor(user_query: Query):
#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         config=types.GenerateContentConfig(
#             system_instruction=career_prompt
#         ),
#         contents=user_query.query
#     )
#     return {"response": response.text}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from google.genai import types
import json
from prompt import prompt

# Initialize Gemini client
client = genai.Client(api_key="AIzaSyDRlXLDuZjxoRo-oLY_Gijclv06daIxPdQ")

# Initialize FastAPI app
app = FastAPI(title="Career Advisor API", version="1.0")

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        
    allow_credentials=True,
    allow_methods=["*"],        
    allow_headers=["*"],        
)

# Request body schema
class ChatRequest(BaseModel):
    messages: str   # frontend sends messages as stringified JSON

# System instruction (career advisor prompt)
career_prompt = prompt

@app.post("/ask")
def ask_career_advisor(req: ChatRequest):
    # Convert messages string back into Python list
    try:
        messages = json.loads(req.messages)
    except Exception:
        return {"response": "⚠️ Error: Could not parse messages."}

    # Flatten into conversation text for Gemini
    conversation = ""
    for msg in messages:
        role = "You" if msg["role"] == "user" else "AI"
        conversation += f"{role}: {msg['content']}\n"

    # Send to Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=career_prompt
        ),
        contents=conversation
    )

    return {"response": response.text}
