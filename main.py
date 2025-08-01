from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import re

def clean_response(text):
    return re.sub(r'<think>.*?</think>', '', text).strip()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is missing from your .env file.")

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama3-8b-8192",
    temperature=0.1,
    max_tokens=1000,
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
async def root():
    return {"message": "Chatbot API is running."}

@app.get("/chat")
async def chat_get(message: str = ""):
    if not message:
        return {"reply": "No message received."}
    
    prompt = f"System: You are Deepseek, a helpful AI assistant, also known as Gemini. The user is continuing a conversation with you. Be helpful and friendly, and do not re-introduce yourself.\nUser: {message}"
    response = llm.invoke(prompt)
    cleaned_content = clean_response(response.content)
    return {"reply": cleaned_content}

@app.post("/chat")
async def chat_endpoint(chat_request: ChatRequest):
    user_message = chat_request.message
    if not user_message:
        return {"reply": "No message received."}
    
    prompt = f"System: You are Deepseek, a helpful AI assistant, also known as Gemini. The user is continuing a conversation with you. Be helpful and friendly, and do not re-introduce yourself.\nUser: {user_message}"
    response = llm.invoke(prompt)
    cleaned_content = clean_response(response.content)
    return {"reply": cleaned_content}

# To run this backend, use:
# uvicorn main:app --reload