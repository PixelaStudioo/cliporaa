import os, re, json, secrets
from urllib.parse import urlparse
import httpx
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, HttpUrl

app=FastAPI(title="Clipora AI Worker")
HF_TOKEN=os.getenv("HF_TOKEN","")
HF_ASR_MODEL=os.getenv("HF_ASR_MODEL","openai/whisper-large-v3")
HF_CHAT_MODEL=os.getenv("HF_CHAT_MODEL","Qwen/Qwen2.5-7B-Instruct")
WORKER_SECRET=os.getenv("WORKER_SECRET","")

class Job(BaseModel):
    url: HttpUrl

def authorize(auth):
    if not WORKER_SECRET or not secrets.compare_digest((auth or "").replace("Bearer ",""),WORKER_SECRET):
        raise HTTPException(401,"Unauthorized")

async def hf_chat(prompt):
    if not HF_TOKEN: raise HTTPException(503,"HF_TOKEN belum dikonfigurasi.")
    endpoint="https://router.huggingface.co/v1/chat/completions"
    headers={"Authorization":f"Bearer {HF_TOKEN}","Content-Type":"application/json"}
    payload={"model":HF_CHAT_MODEL,"messages":[{"role":"system","content":"You analyze video transcripts and propose short-form clips. Return only valid JSON."},{"role":"user","content":prompt}],"temperature":0.3}
    async with httpx.AsyncClient(timeout=120) as client:
        r=await client.post(endpoint,headers=headers,json=payload)
        if r.status_code>=400: raise HTTPException(502,f"Hugging Face chat error: {r.text[:500]}")
        data=r.json()
        return data["choices"][0]["message"]["content"]

@app.get("/health")
def health(): return {"ok":True,"service":"clipora-worker"}

@app.post("/analyze")
async def analyze(job:Job, authorization:str|None=Header(default=None)):
    authorize(authorization)
    # MVP safety: accept only direct video file URLs, not arbitrary social-media pages.
    url=str(job.url)
    parsed=urlparse(url)
    if parsed.scheme not in ("http","https"): raise HTTPException(400,"URL tidak valid.")
    if not HF_TOKEN: raise HTTPException(503,"HF_TOKEN belum dikonfigurasi pada worker.")
    # Remote downloads are intentionally not implemented in this starter.
    # Add an authorized source connector or upload flow with size/time limits before enabling ingestion.
    path=parsed.path.lower()
    if not re.search(r"\.(mp4|webm|mov|m4v)$",path):
        raise HTTPException(400,"MVP ini menerima tautan langsung berakhiran MP4, WebM, MOV, atau M4V. Halaman YouTube/TikTok/Instagram belum didukung.")
    raise HTTPException(501,"Konektor ingestion dan pipeline FFmpeg belum diaktifkan. Starter ini menyiapkan API worker dan konfigurasi Hugging Face; jangan menganggap klip sudah dibuat.")
