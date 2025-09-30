from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database

router = APIRouter(prefix="/technologies", tags=["Technologies"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Technology)
def add_technology(tech: schemas.TechnologyCreate, company_id: int, db: Session = Depends(get_db)):
    db_company = db.query(models.Company).filter(models.Company.id == company_id).first()
    if not db_company:
        raise HTTPException(status_code=404, detail="Company not found")
    db_tech = models.Technology(company_id=company_id, **tech.dict())
    db.add(db_tech)
    db.commit()
    db.refresh(db_tech)
    return db_tech

@router.get("/{company_id}", response_model=List[schemas.Technology])
def get_company_technologies(company_id: int, db: Session = Depends(get_db)):
    techs = db.query(models.Technology).filter(models.Technology.company_id == company_id).all()
    if not techs:
        raise HTTPException(status_code=404, detail="No technologies found for this company")
    return techs
