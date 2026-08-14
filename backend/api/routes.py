"""
TruthLens AI - API Route Handlers (Phase 5)
Defines /api/health, /api/predict, and /api/analyze API endpoints.
"""

from fastapi import APIRouter, HTTPException
from backend.models.schema import (
    PredictRequest,
    PredictResponse,
    AnalyzeRequest,
    AnalyzeResponse,
    HealthResponse,
    AIEstimate
)
from backend.services.ml_service import ml_service
from backend.services.explain_service import explain_service
from backend.services.credibility_service import credibility_service
from backend.services.ai_estimator_service import ai_estimator_service
from backend.services.gibberish_service import gibberish_service

router = APIRouter(prefix="/api", tags=["Analysis"])

@router.get("/health", response_model=HealthResponse)
def health_check():
    """
    Health check endpoint returning system status and model load status.
    """
    return HealthResponse(
        status="healthy",
        model_loaded=ml_service.is_loaded
    )

@router.post("/predict", response_model=PredictResponse)
def predict_article(payload: PredictRequest):
    """
    Fast prediction endpoint returning user-friendly classification and confidence percentage.
    """
    headline = payload.headline or ""
    text = payload.text or ""

    if not headline.strip() and not text.strip():
        raise HTTPException(
            status_code=400,
            detail="Request input is empty. Please provide headline or text."
        )

    res = ml_service.predict(headline, text)
    return PredictResponse(
        prediction=res["prediction"],
        confidence=res["confidence"],
        model_assessment=True
    )

@router.post("/analyze", response_model=AnalyzeResponse)
def analyze_article(payload: AnalyzeRequest):
    """
    Comprehensive analysis endpoint. Performs real ML classification and confidence estimation,
    returning structured response with real explainability signals and future module placeholders.
    """
    headline = payload.headline or ""
    text = payload.text or ""
    url = payload.url or ""

    if not headline.strip() and not text.strip():
        raise HTTPException(
            status_code=400,
            detail="Request input is empty. Please provide at least a headline or article body text."
        )

    res = ml_service.predict(headline, text)
    
    # Generate real-time feature explainability analysis
    important_words, signals = explain_service.generate_explanations(
        ml_service.vectorizer,
        ml_service.model,
        headline,
        text
    )

    # Perform real domain credibility classification
    source_info = credibility_service.check_credibility(url)

    # Content quality / Gibberish detection signal
    gibberish_res = gibberish_service.detect_gibberish(text)
    gibberish_modifier = gibberish_res.get("modifier", 0.0) if gibberish_res.get("is_gibberish") else 0.0
    if gibberish_res.get("is_gibberish") and gibberish_res.get("warning_signal"):
        signals.append(gibberish_res["warning_signal"])

    # Phase 9: Calculate Risk Score & Verification Recommendations
    pred = res["prediction"]
    conf = res["confidence"]  # Percentage (0 - 100)
    
    base_risk = conf if pred == "LIKELY FAKE" else (100.0 - conf)
    
    category = source_info.get("category", "")
    if category == "Known Low-Trust Source":
        modifier = 15.0
    elif category == "Known Trusted Source":
        modifier = -15.0
    else:
        modifier = 0.0  # Unknown or No URL Provided -> 0 modifier
        
    raw_risk_score = base_risk + modifier + gibberish_modifier
    risk_score = round(max(5.0, min(99.0, raw_risk_score)), 1)
    
    if risk_score >= 65.0:
        risk_level = "HIGH"
    elif risk_score >= 35.0:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"
        
    if pred == "LIKELY FAKE":
        if category == "Known Low-Trust Source":
            ver_msg = "🚨 High Risk Warning: This article is classified as LIKELY FAKE and is published on a low-trust domain. Independent verification is strongly recommended before sharing."
        elif category == "Known Trusted Source":
            ver_msg = "⚠️ Verification Required: Flagged as suspicious by the ML model based on text patterns, despite being hosted on a trusted domain. Review carefully."
        else:
            ver_msg = "🚨 High Risk Warning: Flagged as suspicious by the ML model. The source has no established credibility record in our database."
    else:
        if category == "Known Low-Trust Source":
            ver_msg = "⚠️ Source Alert: Evaluated as LIKELY REAL based on writing style, but is published on a low-trust domain. Proceed with caution."
        elif category == "Known Trusted Source":
            ver_msg = "🛡️ Lower Risk: Evaluated as LIKELY REAL and hosted on a recognized trusted domain. Independent verification is still recommended."
        else:
            ver_msg = "ℹ️ Linguistic Assessment: Evaluated as LIKELY REAL based on writing style. The source is unknown or not provided. Standard verification recommended."

    ai_est = ai_estimator_service.estimate_writing(text)

    return AnalyzeResponse(
        prediction=res["prediction"],
        confidence=res["confidence"],
        model_assessment=True,
        risk_score=risk_score,
        trust_score=int(risk_score),  # Numeric risk score
        risk_level=risk_level,
        important_words=important_words,
        signals=signals,
        source_information=source_info,
        verification_message=ver_msg,
        ai_generation_estimate=AIEstimate(
            score=ai_est["score"],
            category=ai_est["category"],
            explanation=ai_est["explanation"],
            detected_signals=ai_est["detected_signals"]
        )
    )
