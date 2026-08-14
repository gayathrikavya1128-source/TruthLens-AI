"""
TruthLens AI - Backend Pydantic Schemas
Defines request validation and response payload structure for API endpoints.
"""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

# --- Request Schemas ---

class PredictRequest(BaseModel):
    headline: Optional[str] = Field(default="", description="News headline text")
    text: Optional[str] = Field(default="", description="Full news article body text")

    class Config:
        json_schema_extra = {
            "example": {
                "headline": "Breaking: Scientists Discover Miracle Cure Overnight",
                "text": "Sources confirm an unbelievable breakthrough that suppresses all illnesses immediately without side effects."
            }
        }

class AnalyzeRequest(BaseModel):
    headline: Optional[str] = Field(default="", description="News headline text")
    text: Optional[str] = Field(default="", description="Full news article body text")
    url: Optional[str] = Field(default="", description="Optional news source web URL")

    class Config:
        json_schema_extra = {
            "example": {
                "headline": "Breaking: Scientists Discover Miracle Cure Overnight",
                "text": "Sources confirm an unbelievable breakthrough that suppresses all illnesses immediately.",
                "url": "https://unverified-viral-news-daily.org/article/9928"
            }
        }

# --- Response Schemas ---

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    version: str = "1.0.0"

class PredictResponse(BaseModel):
    prediction: str           # "LIKELY FAKE" or "LIKELY REAL"
    confidence: float          # Confidence percentage (e.g. 94.5)
    model_assessment: bool = True

class AIEstimate(BaseModel):
    score: int
    category: str
    explanation: str
    detected_signals: List[str]

class AnalyzeResponse(BaseModel):
    prediction: str           # Real ML prediction ("LIKELY FAKE" or "LIKELY REAL")
    confidence: float          # Real ML confidence percentage (e.g. 94.5)
    model_assessment: bool = True
    
    # Phase 9 Risk & Verification Fields
    risk_score: Optional[float] = Field(default=None, description="Phase 9 Risk Score")
    trust_score: Optional[int] = Field(default=None, description="Deprecated/Assessment Score")
    risk_level: Optional[str] = Field(default="PENDING_PHASE_9", description="Phase 9 Risk Level")
    important_words: List[Dict[str, Any]] = Field(default_factory=list, description="Phase 7 Word Weights")
    signals: List[str] = Field(default_factory=list, description="Phase 7 Flagged Signals")
    source_information: Dict[str, Any] = Field(default_factory=lambda: {"status": "Phase 8 Source Analysis"}, description="Phase 8 Domain Analysis")
    verification_message: str = Field(default="Verification details will be provided in Phase 9", description="Phase 9 Advice")
    ai_generation_estimate: AIEstimate = Field(..., description="Experimental AI writing estimate")
