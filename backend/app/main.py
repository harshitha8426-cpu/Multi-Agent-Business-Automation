from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import Base, engine
from app.routers import auth, workflows, approvals, executions, reports, dashboard

app = FastAPI(title=settings.app_name, version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=[settings.frontend_origin], allow_credentials=True,
                   allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"], allow_headers=["Authorization", "Content-Type"])
app.include_router(auth.router)
app.include_router(workflows.router)
app.include_router(approvals.router)
app.include_router(executions.router)
app.include_router(reports.router)
app.include_router(dashboard.router)

@app.on_event("startup")
def startup():
    # Convenience for local MVP. Replace with Alembic migrations in production.
    Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok", "service": settings.app_name}
