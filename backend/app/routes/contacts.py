from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database

router = APIRouter(prefix="/contacts", tags=["Contacts"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Contact)
def add_contact(contact: schemas.ContactCreate, company_id: int, db: Session = Depends(get_db)):
    db_company = db.query(models.Company).filter(models.Company.id == company_id).first()
    if not db_company:
        raise HTTPException(status_code=404, detail="Company not found")
    db_contact = models.Contact(company_id=company_id, **contact.dict())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact

@router.get("/{company_id}", response_model=List[schemas.Contact])
def get_company_contacts(company_id: int, db: Session = Depends(get_db)):
    contacts = db.query(models.Contact).filter(models.Contact.company_id == company_id).all()
    if not contacts:
        raise HTTPException(status_code=404, detail="No contacts found for this company")
    return contacts
