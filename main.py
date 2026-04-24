import os
import io
import pdfplumber
import docx
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

PROMPTS = {
    "small": "Summarize this document in 3-5 concise bullet points.",
    "medium": "Summarize this document in 6-10 bullet points grouped by topic.",
    "detailed": "Give a full detailed breakdown of this document with all key points.",
}

def extract_text(file_bytes: bytes, filename: str) -> str:
    if filename.endswith(".pdf"):
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages)
    elif filename.endswith(".docx"):
        doc = docx.Document(io.BytesIO(file_bytes))
        return "\n".join(p.text for p in doc.paragraphs)
    raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported.")

@app.post("/summarize")
async def summarize(file: UploadFile = File(...), detail: str = Form("medium")):
    if detail not in PROMPTS:
        raise HTTPException(status_code=400, detail="Invalid detail level.")
    
    file_bytes = await file.read()
    text = extract_text(file_bytes, file.filename)

    if not text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from the file.")

    chat = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": PROMPTS[detail]},
            {"role": "user", "content": text[:8000]},
        ],
    )
    return {"summary": chat.choices[0].message.content}
