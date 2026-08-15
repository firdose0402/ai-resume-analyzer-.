import json
import os
from typing import Dict, Any
from openai import OpenAI
from app.config import settings
from app.models import ResumeAnalysis, Skill


class AIAnalyzer:
    def __init__(self):
        self.client = OpenAI(
            api_key=settings.NVIDIA_API_KEY,
            base_url=settings.NVIDIA_BASE_URL
        )
        self.model = settings.NVIDIA_MODEL

    def analyze_resume(self, resume_text: str) -> ResumeAnalysis:
        if not settings.NVIDIA_API_KEY:
            raise ValueError("NVIDIA_API_KEY not configured")

        prompt = self._build_analysis_prompt(resume_text)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert resume analyzer and career coach. Analyze resumes thoroughly and provide structured JSON output. Return ONLY raw JSON, no markdown, no explanations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=4000
            )

            content = response.choices[0].message.content.strip()
            content = self._extract_json(content)
            result = json.loads(content)
            return self._parse_analysis_result(result)

        except Exception as e:
            raise ValueError(f"AI analysis failed: {str(e)}")

    def _extract_json(self, content: str) -> str:
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        return content.strip()

    def _build_analysis_prompt(self, resume_text: str) -> str:
        return f"""
Analyze the following resume text and provide a comprehensive analysis in JSON format.

RESUME TEXT:
{resume_text[:8000]}

Return ONLY valid JSON with this exact structure:
{{
  "technical_skills": [
    {{"name": "skill name", "category": "technical", "confidence": 0.9}}
  ],
  "soft_skills": [
    {{"name": "skill name", "category": "soft", "confidence": 0.8}}
  ],
  "education": [
    {{"degree": "degree name", "institution": "institution name", "year": "year", "field_of_study": "field"}}
  ],
  "certifications": [
    {{"name": "cert name", "issuer": "issuer", "year": "year", "expiry": "expiry"}}
  ],
  "projects": [
    {{"name": "project name", "description": "description", "technologies": ["tech1", "tech2"], "url": "url"}}
  ],
  "work_experience": [
    {{"title": "job title", "company": "company", "start_date": "date", "end_date": "date", "description": ["bullet1", "bullet2"], "location": "location"}}
  ],
  "missing_skills": ["skill1", "skill2"],
  "recommended_skills": ["skill1", "skill2"],
  "suitable_job_roles": ["role1", "role2"],
  "strengths": ["strength1", "strength2"],
  "weaknesses": ["weakness1", "weakness2"],
  "ats_score": 75,
  "overall_score": 78,
  "improvement_suggestions": ["suggestion1", "suggestion2"]
}}

Guidelines:
- Extract ALL technical skills (programming languages, frameworks, tools, platforms, databases, etc.)
- Extract ALL soft skills (communication, leadership, problem-solving, teamwork, etc.)
- Extract education with degree, institution, year, field of study
- Extract certifications with name, issuer, year, expiry
- Extract projects with name, description, technologies used
- Extract work experience with title, company, dates, description bullets, location
- Identify missing skills based on current market demands for their experience level
- Recommend skills that would complement their profile
- Suggest suitable job roles matching their experience
- List 3-5 key strengths
- List 3-5 areas for improvement/weaknesses
- Calculate ATS score (0-100) based on keyword relevance, formatting, completeness
- Calculate overall score (0-100) based on experience quality, skills, education, projects
- Provide 5-8 practical, actionable improvement suggestions
"""

    def _parse_analysis_result(self, result: Dict[str, Any]) -> ResumeAnalysis:
        technical_skills = [
            Skill(name=s.get("name", ""), category="technical", confidence=s.get("confidence", 0.8))
            for s in result.get("technical_skills", [])
        ]
        soft_skills = [
            Skill(name=s.get("name", ""), category="soft", confidence=s.get("confidence", 0.8))
            for s in result.get("soft_skills", [])
        ]

        return ResumeAnalysis(
            technical_skills=technical_skills,
            soft_skills=soft_skills,
            education=result.get("education", []),
            certifications=result.get("certifications", []),
            projects=result.get("projects", []),
            work_experience=result.get("work_experience", []),
            missing_skills=result.get("missing_skills", []),
            recommended_skills=result.get("recommended_skills", []),
            suitable_job_roles=result.get("suitable_job_roles", []),
            strengths=result.get("strengths", []),
            weaknesses=result.get("weaknesses", []),
            ats_score=result.get("ats_score", 0),
            overall_score=result.get("overall_score", 0),
            improvement_suggestions=result.get("improvement_suggestions", [])
        )


def analyze_resume(resume_text: str) -> ResumeAnalysis:
    analyzer = AIAnalyzer()
    return analyzer.analyze_resume(resume_text)