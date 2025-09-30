from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database

router = APIRouter(prefix="/companies", tags=["Companies"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Company)
def create_company(company: schemas.CompanyCreate, db: Session = Depends(get_db)):
    db_company = models.Company(**company.dict())
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    return db_company

@router.get("/", response_model=List[schemas.Company])
def get_companies(
    technology: str = None,
    country: str = None,
    industry: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Company)
    if country:
        query = query.filter(models.Company.country == country)
    if industry:
        query = query.filter(models.Company.industry == industry)
    if technology:
        query = query.join(models.Technology).filter(models.Technology.technology_name == technology)
    return query.all()
