from .services import email_service

def scan_company(db: Session, company: models.Company):
    if not company.website:
        return []

    techs = builtwith.lookup_technologies(company.website)
    if not any("ERP" in " ".join(t.get("categories", [])) or "NetSuite" in t["name"] for t in techs):
        techs += wappalyzer.lookup_technologies(company.website)

    added = []
    for t in techs:
        if "ERP" in " ".join(t.get("categories", [])) or "NetSuite" in t["name"]:
            exists = (
                db.query(models.Technology)
                .filter(models.Technology.company_id == company.id,
                        models.Technology.technology_name == t["name"])
                .first()
            )
            if not exists:
                db_tech = models.Technology(
                    company_id=company.id,
                    technology_name=t["name"],
                    source="Scheduler"
                )
                db.add(db_tech)
                db.commit()
                db.refresh(db_tech)
                added.append(db_tech.technology_name)

    if added:
        logger.info(f"✅ {company.name}: Added {added}")
        # Send email notification
        subject = f"New ERP detected for {company.name}"
        body = f"The following ERP(s) were detected for {company.name} ({company.website}):\n\n" + "\n".join(added)
        email_service.send_email(subject, body)
    else:
        logger.info(f"ℹ️ {company.name}: No new ERP detected")
