from typing import List, Optional
from pydantic import BaseModel, Field


class Skill(BaseModel):
    name: str
    category: str = "technical"
    confidence: float = Field(ge=0, le=1, default=0.8)


class Education(BaseModel):
    degree: str
    institution: str
    year: Optional[str] = None
    field_of_study: Optional[str] = None


class Certification(BaseModel):
    name: str
    issuer: str
    year: Optional[str] = None
    expiry: Optional[str] = None


class Project(BaseModel):
    name: str
    description: str
    technologies: List[str] = []
    url: Optional[str] = None


class WorkExperience(BaseModel):
    title: str
    company: str
    start_date: str
    end_date: Optional[str] = None
    description: List[str] = []
    location: Optional[str] = None


class ResumeAnalysis(BaseModel):
    technical_skills: List[Skill] = []
    soft_skills: List[Skill] = []
    education: List[Education] = []
    certifications: List[Certification] = []
    projects: List[Project] = []
    work_experience: List[WorkExperience] = []
    missing_skills: List[str] = []
    recommended_skills: List[str] = []
    suitable_job_roles: List[str] = []
    strengths: List[str] = []
    weaknesses: List[str] = []
    ats_score: int = Field(ge=0, le=100, default=0)
    overall_score: int = Field(ge=0, le=100, default=0)
    improvement_suggestions: List[str] = []


class ResumeUploadResponse(BaseModel):
    success: bool
    filename: str
    text_length: int
    analysis: Optional[ResumeAnalysis] = None
    error: Optional[str] = None