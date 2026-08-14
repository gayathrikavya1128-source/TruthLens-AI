import sys
import os

# Add root to python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.ai_estimator_service import ai_estimator_service
from backend.services.ml_service import ml_service
from backend.services.explain_service import explain_service
from backend.services.credibility_service import credibility_service

def test_ai_estimator():
    print("=" * 70)
    print("TruthLens AI - Phase 11 AI-Writing Estimator Test Suite")
    print("=" * 70)

    # Test 1: Highly repetitive / formulaic text
    print("\n[TEST 1] Testing highly repetitive/formulaic text...")
    text_1 = (
        "Sources confirm an unbelievable breakthrough. This incredible discovery changes everything. "
        "Experts say this amazing development will transform the future. This groundbreaking result is truly unprecedented."
    )
    res_1 = ai_estimator_service.estimate_writing(text_1)
    print(f"  Word Count: {len(text_1.split())}")
    print(f"  Score:      {res_1['score']}/100")
    print(f"  Category:   {res_1['category']}")
    print(f"  Explanation:{res_1['explanation']}")
    print(f"  Signals:    {res_1['detected_signals']}")

    # Test 2: Natural varied text
    print("\n[TEST 2] Testing natural varied text...")
    text_2 = (
        "During the late afternoon meeting, the committee debated several proposals for the park renovation project. "
        "A few members expressed concern regarding the proposed budget increases, suggesting that we should instead focus on basic repairs first. "
        "Others felt strongly that a complete overhaul was necessary to attract tourism, pointing to successful revitalization efforts in neighboring towns."
    )
    res_2 = ai_estimator_service.estimate_writing(text_2)
    print(f"  Word Count: {len(text_2.split())}")
    print(f"  Score:      {res_2['score']}/100")
    print(f"  Category:   {res_2['category']}")
    print(f"  Explanation:{res_2['explanation']}")
    print(f"  Signals:    {res_2['detected_signals']}")

    # Test 3: Very short text (under 15 words)
    print("\n[TEST 3] Testing very short text (under 15 words)...")
    text_3 = "Miracle cure hidden for decades by corrupt doctors."
    res_3 = ai_estimator_service.estimate_writing(text_3)
    print(f"  Word Count: {len(text_3.split())}")
    print(f"  Score:      {res_3['score']}/100")
    print(f"  Category:   {res_3['category']}")
    print(f"  Explanation:{res_3['explanation']}")
    print(f"  Signals:    {res_3['detected_signals']}")

    print("\n" + "=" * 70)
    print("Verifying Independence of Estimator from Real/Fake Classification")
    print("=" * 70)
    
    # We will verify that running predictions with different texts has no side effects on ml_service, explain_service, credibility_service, etc.
    headline = "BREAKING: Incredible Cure Revealed!"
    url = "https://unverified-viral-news-daily.org/article/9928"
    
    print("\nAnalyzing with natural text:")
    ml_res_natural = ml_service.predict(headline, text_2)
    explain_res_natural = explain_service.generate_explanations(ml_service.vectorizer, ml_service.model, headline, text_2)
    source_res_natural = credibility_service.check_credibility(url)
    
    print(f"  Prediction: {ml_res_natural['prediction']}")
    print(f"  Confidence: {ml_res_natural['confidence']}%")
    print(f"  Credibility Category: {source_res_natural['category']}")
    
    print("\nAnalyzing with formulaic/repetitive text:")
    ml_res_rep = ml_service.predict(headline, text_1)
    explain_res_rep = explain_service.generate_explanations(ml_service.vectorizer, ml_service.model, headline, text_1)
    source_res_rep = credibility_service.check_credibility(url)
    
    print(f"  Prediction: {ml_res_rep['prediction']}")
    print(f"  Confidence: {ml_res_rep['confidence']}%")
    print(f"  Credibility Category: {source_res_rep['category']}")
    
    print("\nAll tests completed.")

if __name__ == "__main__":
    test_ai_estimator()
