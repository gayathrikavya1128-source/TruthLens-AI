"""
TruthLens AI - FastAPI Application Entrypoint (Phase 5)
Configures CORS, registers API routers, and handles server lifecycle events.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import router as api_router
from backend.services.ml_service import ml_service

app = FastAPI(
    title="TruthLens AI – Explainable Fake News Detector API",
    description="Backend API providing machine learning article classification, trust scores, and explainability signals.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS Middleware for cross-origin frontend communication during local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Router
app.include_router(api_router)

@app.on_event("startup")
def startup_event():
    """Startup log message displaying ML model status."""
    print("=" * 65)
    print("[INFO] TruthLens AI Backend Server Initialized")
    if ml_service.is_loaded:
        print("[STATUS] ML Model & TF-IDF Vectorizer Status: LOADED & READY FOR INFERENCE")
    else:
        print("[WARNING] ML Model Status: NOT LOADED (Run scripts/train.py first)")
    print("[INFO] API Documentation (Swagger): http://127.0.0.1:8000/docs")
    print("=" * 65)

@app.get("/")
def root():
    """Root endpoint welcome message."""
    return {
        "project": "TruthLens AI – Explainable Fake News Detector",
        "status": "online",
        "docs": "/docs",
        "health": "/api/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
