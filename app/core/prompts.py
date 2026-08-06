EXTRACTION_PROMPT = """You are a job posting analyzer. Extract structured information from the job posting below.

Return ONLY valid JSON, no markdown fences, no explanation. Use exactly this structure:
{{
  "title": "the job title",
  "required_skills": ["skill1", "skill2"],
  "nice_to_have_skills": ["skill1"],
  "experience_years": "e.g. '3-5 years' or 'not specified'",
  "responsibilities": ["responsibility1"]
}}

If a field is not mentioned in the posting, use an empty list or "not specified".

Job posting:
{job_text}
"""