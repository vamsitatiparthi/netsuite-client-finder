from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, TIMESTAMP, func
from sqlalchemy.orm import relationship
from .database import Base

class Company(Base):
    __tablename__ = "companies"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    website = Column(String, unique=True)
    industry = Column(String)
    country = Column(String)
    employee_count = Column(Integer)
    revenue = Column(Numeric)
    created_at = Column(TIMESTAMP, server_default=func.now())

    technologies = relationship("Technology", back_populates="company", cascade="all, delete-orphan")
    contacts = relationship("Contact", back_populates="company", cascade="all, delete-orphan")

class Technology(Base):
    __tablename__ = "technologies"
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id", ondelete="CASCADE"))
    technology_name = Column(String)
    source = Column(String)
    detected_at = Column(TIMESTAMP, server_default=func.now())

    company = relationship("Company", back_populates="technologies")

class Contact(Base):
    __tablename__ = "contacts"
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id", ondelete="CASCADE"))
    full_name = Column(String)
    job_title = Column(String)
    email = Column(String)
    linkedin_url = Column(String)
    created_at = Column(TIMESTAMP, server_default=func.now())

    company = relationship("Company", back_populates="contacts")
