from dataclasses import dataclass, asdict
from typing import Dict


VALID_STAGES = [
    "Applied",
    "Shortlisted",
    "Assessment",
    "Interview",
    "Selected",
    "Rejected",
    "Withdrawn",
]


@dataclass
class JobApplication:
    application_id: str
    company: str
    role: str
    application_date: str
    stage: str
    location: str = ""
    job_type: str = "Internship"
    follow_up_date: str = ""
    notes: str = ""

    def to_dict(self) -> Dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict):
        return cls(**data)
