from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, database
from ..services import builtwith, wappalyzer

router = APIRouter(prefix="/lookup", tags=["Lookup"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{company_id}")
def detect_technologies(company_id: int, db: Session = Depends(get_db)):
    db_company = db.query(models.Company).filter(models.Company.id == company_id).first()
    if not db_company:
        raise HTTPException(status_code=404, detail="Company not found")

    if not db_company.website:
        raise HTTPException(status_code=400, detail="Company has no website to lookup")

    # Step 1: Try BuiltWith
    techs = builtwith.lookup_technologies(db_company.website)

    # Step 2: If no ERP detected, try Wappalyzer
    if not any("ERP" in " ".join(t.get("categories", [])) or "NetSuite" in t["name"] for t in techs):
        techs += wappalyzer.lookup_technologies(db_company.website)

    # Save detected ERP-related technologies
    added = []
    for t in techs:
        if "ERP" in " ".join(t.get("categories", [])) or "NetSuite" in t["name"]:
            db_tech = models.Technology(
                company_id=company_id,
                technology_name=t["name"],
                source="BuiltWith/Wappalyzer"
            )
            db.add(db_tech)
            db.commit()
            db.refresh(db_tech)
            added.append(db_tech.technology_name)

    return {
        "company": db_company.name,
        "website": db_company.website,
        "detected_technologies": added or ["No ERP detected"]
    }
