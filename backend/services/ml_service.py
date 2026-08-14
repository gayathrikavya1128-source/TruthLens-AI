"""
TruthLens AI - Machine Learning Inference Service (Phase 5)
Loads trained TF-IDF vectorizer & Logistic Regression model to perform real-time predictions.
Reuses the exact same preprocessing logic from backend/utils/text_cleaner.py.
"""

import os
import json
import joblib
from fastapi import HTTPException

from backend.utils.text_cleaner import combine_headline_and_body

class MLService:
    def __init__ (self):
        self.model = None
        self.vectorizer = None
        self.config = None
        self.is_loaded = False
        self.load_model_artifacts()

    def load_model_artifacts(self):
        """Loads trained model, TF-IDF vectorizer, and metadata configuration."""
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        models_dir = os.path.join(project_root, "models")

        model_path = os.path.join(models_dir, "fake_news_model.pkl")
        vectorizer_path = os.path.join(models_dir, "tfidf_vectorizer.pkl")
        config_path = os.path.join(models_dir, "prep_config.json")

        if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
            print("⚠️ WARNING: Trained model files not found in models/ directory.")
            self.is_loaded = False
            return

        try:
            self.model = joblib.load(model_path)
            self.vectorizer = joblib.load(vectorizer_path)
            
            if os.path.exists(config_path):
                with open(config_path, "r", encoding="utf-8") as f:
                    self.config = json.load(f)

            self.is_loaded = True
            print("[INFO] TruthLens ML Model & Vectorizer loaded successfully into memory.")
        except Exception as e:
            print(f"[ERROR] Error loading model artifacts: {e}")
            self.is_loaded = False

    def predict(self, headline: str, text: str) -> dict:
        """
        Executes prediction pipeline on news headline & body text.

        Returns:
            dict containing user-friendly prediction ("LIKELY FAKE" / "LIKELY REAL")
            and confidence probability score.
        """
        if not self.is_loaded:
            raise HTTPException(
                status_code=503,
                detail="ML Model is not loaded. Please ensure Phase 4 model training has been completed."
            )

        # 1. Combine and clean input using standard pipeline cleaner
        cleaned_input = combine_headline_and_body(headline, text)

        # 2. Validate input length
        if not cleaned_input or len(cleaned_input.split()) < 3:
            raise HTTPException(
                status_code=400,
                detail="Please provide a valid news headline or article body (at least 3 words required)."
            )

        # 3. Transform text using fitted TF-IDF vectorizer
        vectorized_input = self.vectorizer.transform([cleaned_input])

        # 4. Predict class & calculate probability confidence
        # Class 0 -> LIKELY FAKE
        # Class 1 -> LIKELY REAL
        pred_class = int(self.model.predict(vectorized_input)[0])
        probabilities = self.model.predict_proba(vectorized_input)[0]
        
        confidence_score = round(float(probabilities[pred_class]) * 100, 2)
        prediction_label = "LIKELY REAL" if pred_class == 1 else "LIKELY FAKE"

        return {
            "prediction": prediction_label,
            "confidence": confidence_score,
            "raw_class": pred_class
        }

# Global singleton instance of MLService
ml_service = MLService()
