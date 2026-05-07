# main.py
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from routers import auth, students
import model.user
from model.students import Student

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    version="1.0.0",
    description="API for managing students and authentication"
)

# ✅ CORRECT CORS FIX (IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # ✅ allow all frontend ports (5173, 5174, 5175)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(students.router, prefix="/api/v1/students", tags=["Students"])

# ✅ Root endpoint
@app.get("/")
def root():
    return {"message": "Student API is running"}

# ✅ Health check
@app.get("/health")
def health():
    return {"status": "ok"}

# ✅ Startup event
@app.on_event("startup")
def startup_event():
    print("🚀 Server started successfully")