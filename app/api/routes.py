import json
from fastapi import APIRouter
from app.api.schemas import JobPostingRequest, JobAnalysis
from app.core.prompts import EXTRACTION_PROMPT
from app.services.llm import complete

router = APIRouter()

@router.post("/job/analyze", response_model=JobAnalysis)
def analyze_job(request: JobPostingRequest):
    prompt = EXTRACTION_PROMPT.format(job_text=request.text)
    raw = complete(prompt)
    data = json.loads(raw)
    return JobAnalysis(**data)

# TODO: Add error handling for JSON parsing and LLM response validation