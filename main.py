from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers import entries

app = FastAPI(title="Mental Health Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ SAFE DB INIT (won't crash app silently)
@app.on_event("startup")
def startup():
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Database connected successfully")
    except Exception as e:
        print("❌ Database connection failed:", e)

app.include_router(entries.router)

@app.get("/")
def root():
    return {"message": "Mental Health Tracker API is running"}