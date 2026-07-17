from fastapi import FastAPI

from database import Base, engine, SessionLocal
from services.data_store import seed_data

from routers.student_router import router as student_router
from routers.enrollment_router import router as enrollment_router

Base.metadata.create_all(bind=engine)

db = SessionLocal()
seed_data(db)
db.close()

app = FastAPI(
    title="Student Management API"
)

app.include_router(student_router)
app.include_router(enrollment_router)