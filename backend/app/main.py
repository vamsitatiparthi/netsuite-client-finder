from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models, database
from .routes import companies, technologies, contacts, lookup
from .scheduler import start_scheduler

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="NetSuite Client Finder")

app.include_router(companies.router)
app.include_router(technologies.router)
app.include_router(contacts.router)
app.include_router(lookup.router)

# CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Start scheduler
start_scheduler()

@app.get("/")
def root():
    return {"message": "Welcome to NetSuite Client Finder API 🚀"}
