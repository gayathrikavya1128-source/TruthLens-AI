"""
TruthLens AI - Prediction Explainability Service (Phase 7)
Uses trained model coefficients and TF-IDF weights to explain individual predictions.
"""

from typing import List, Dict, Any, Tuple
from backend.utils.text_cleaner import combine_headline_and_body

class ExplainService:
    def generate_explanations(
        self,
        vectorizer,
        model,
        headline: str,
        text: str,
        top_k: int = 8
    ) -> Tuple[List[Dict[str, Any]], List[str]]:
        """
        Calculates feature contributions for a given article headline and body text.
        
        Contribution = TF-IDF weight * Logistic Regression coefficient.
        
        Note:
        - Class 1 (REAL) is positive coefficient.
        - Class 0 (FAKE) is negative coefficient.
        
        To align with frontend expectations (+ fake signal, - real signal):
        - Score = -contribution
        """
        cleaned_text = combine_headline_and_body(headline, text)
        if not cleaned_text or vectorizer is None or model is None:
            return [], []

        # Get the feature names/vocabulary from TF-IDF vectorizer
        feature_names = vectorizer.get_feature_names_out()
        coefficients = model.coef_[0]

        # Transform the single document
        tfidf_vector = vectorizer.transform([cleaned_text])
        coo = tfidf_vector.tocoo()

        contributions = []
        for col, tfidf_val in zip(coo.col, coo.data):
            word = feature_names[col]
            coef = coefficients[col]
            contribution = tfidf_val * coef
            
            # score = -contribution (so positive score supports FAKE, negative supports REAL)
            score = -contribution
            
            contributions.append({
                "word": word,
                "score": float(score),
                "contribution": float(contribution),
                "tfidf": float(tfidf_val),
                "coef": float(coef)
            })

        # Sort by absolute contribution/score magnitude
        contributions = sorted(contributions, key=lambda x: abs(x["score"]), reverse=True)

        important_words = []
        signals = []

        # Keep track of top terms
        for item in contributions[:top_k]:
            word = item["word"]
            score = item["score"]
            
            word_type = "fake" if score > 0 else "real"
            sign = "+" if score > 0 else ""
            
            important_words.append({
                "word": word,
                "score": round(score, 4),
                "type": word_type,
                "explanation": f"Linguistic signal influencing model assessment ({sign}{score:.2f} contribution towards {word_type.upper()})"
            })

        # Formulate general user-friendly explainability signals (avoiding claims of absolute proof)
        fake_words = [item["word"] for item in contributions if item["score"] > 0][:3]
        real_words = [item["word"] for item in contributions if item["score"] < 0][:3]

        if fake_words:
            words_str = ", ".join([f'"{w}"' for w in fake_words])
            signals.append(
                f"Linguistic signals influencing the model assessment towards FAKE classification: {words_str}."
            )
        if real_words:
            words_str = ", ".join([f'"{w}"' for w in real_words])
            signals.append(
                f"Linguistic signals influencing the model assessment towards REAL classification: {words_str}."
            )

        return important_words, signals

explain_service = ExplainService()
