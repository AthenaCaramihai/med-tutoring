from fastapi import FastAPI

from app.health import router as health_router
from app.modules.contact.presentation.router import router as contact_router

app = FastAPI(title="Med Tutoring API", version="0.1.0")

app.include_router(health_router, prefix="/api/v1")
app.include_router(contact_router, prefix="/api/v1/contact")
