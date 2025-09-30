from pydantic import BaseModel
from typing import List, Optional

class TechnologyBase(BaseModel):
    technology_name: str
    source: Optional[str] = None

class TechnologyCreate(TechnologyBase):
    pass

class Technology(TechnologyBase):
    id: int
    class Config:
        orm_mode = True

class ContactBase(BaseModel):
    full_name: str
    job_title: Optional[str] = None
    email: Optional[str] = None
    linkedin_url: Optional[str] = None

class ContactCreate(ContactBase):
    pass

class Contact(ContactBase):
    id: int
    class Config:
        orm_mode = True

class CompanyBase(BaseModel):
    name: str
    website: Optional[str] = None
    industry: Optional[str] = None
    country: Optional[str] = None
    employee_count: Optional[int] = None
    revenue: Optional[float] = None

class CompanyCreate(CompanyBase):
    pass

class Company(CompanyBase):
    id: int
    technologies: List[Technology] = []
    contacts: List[Contact] = []
    class Config:
        orm_mode = True
