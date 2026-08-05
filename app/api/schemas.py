from pydantic import BaseModel

class JobPostingRequest(BaseModel):
    text: str

class JobAnalysis(BaseModel):
    title: str
    required_skills: list[str]
    nice_to_have_skills: list[str]
    experience_years: str
    responsibilities: list[str]

