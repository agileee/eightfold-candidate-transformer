from pydantic import BaseModel
from typing import List, Optional, Dict

class Candidate(BaseModel):
    candidate_id: Optional[str] = None
    full_name: Optional[str] = None
    emails: List[str] = []
    phones: List[str] = []
    location: Optional[str] = None
    links: List[str] = []
    headline: Optional[str] = None
    years_experience: Optional[int] = None
    skills: List[str] = []
    experience: List[Dict] = []
    education: List[Dict] = []
    provenance: Dict = {}
    overall_confidence: Optional[float] = None