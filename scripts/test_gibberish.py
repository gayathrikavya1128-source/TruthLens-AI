import sys
import os

# Add root directory to python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.gibberish_service import gibberish_service
from backend.services.ml_service import ml_service
from backend.services.explain_service import explain_service
from backend.services.credibility_service import credibility_service
from backend.api.routes import analyze_article
from backend.models.schema import AnalyzeRequest

def test_gibberish():
    print("=" * 70)
    print("TruthLens AI - Gibberish & Content Quality Test Suite")
    print("=" * 70)

    # 1. Normal article
    normal_text = "The national weather service has issued a heavy rainfall advisory for the metropolitan region following an intense low-pressure system."
    gib_normal = gibberish_service.detect_gibberish(normal_text)
    print(f"\nNormal Text Gibberish Check: is_gibberish={gib_normal['is_gibberish']}, modifier={gib_normal['modifier']}")

    req_normal = AnalyzeRequest(headline="Weather Advisory Issued", text=normal_text, url="https://reuters.com/article/1")
    res_normal = analyze_article(req_normal)
    print(f"  Prediction: {res_normal.prediction}")
    print(f"  Confidence: {res_normal.confidence}%")
    print(f"  Risk Score: {res_normal.risk_score}")
    print(f"  Signals Count: {len(res_normal.signals)}")

    # 2. Gibberish article
    gibberish_text = "asdfghjkl qwertyuiop zxcvbnm sfhjkashfjksahf asdfghjkl qwertyuiop zxcvbnm sfhjkashfjksahf"
    gib_gib = gibberish_service.detect_gibberish(gibberish_text)
    print(f"\nGibberish Text Check: is_gibberish={gib_gib['is_gibberish']}, modifier={gib_gib['modifier']}")

    req_gib = AnalyzeRequest(headline="Nonsense Headline", text=gibberish_text, url="")
    res_gib = analyze_article(req_gib)
    print(f"  Prediction: {res_gib.prediction}")
    print(f"  Confidence: {res_gib.confidence}%")
    print(f"  Risk Score: {res_gib.risk_score}")
    print(f"  Signals Count: {len(res_gib.signals)}")
    for s in res_gib.signals:
        print(f"    - {s.encode('ascii', 'ignore').decode('ascii')}")

    # Assertions to ensure strict adherence to prompt requirements
    assert res_gib.prediction in ["LIKELY FAKE", "LIKELY REAL"], "Prediction must be preserved"
    assert isinstance(res_gib.confidence, float), "Confidence must be preserved"
    assert any("gibberish" in s.lower() or "unreadable" in s.lower() for s in res_gib.signals), "Gibberish warning signal must be present"

    print("\n[SUCCESS] All gibberish detection tests passed successfully!")

if __name__ == "__main__":
    test_gibberish()
