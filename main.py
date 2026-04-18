import os
from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Gemini sozlamalari
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-pro')

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def read_root():
    return {"status": "CyberSecurity AI Mentor is running"}


@app.post("/ask")
async def ask_mentor(request: ChatRequest):
    instruction = "Sen kiberxavfsizlik bo'yicha professional mentorsan. Faqat axloqiy xakerlik va xavfsizlik haqida javob ber."
    full_prompt = f"{instruction}\n\nFoydalanuvchi savoli: {request.message}"

    response = model.generate_content(full_prompt)
    return {"answer": response.text}