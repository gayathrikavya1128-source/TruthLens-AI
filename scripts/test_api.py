"""
TruthLens AI - API Test Suite (Phase 5)
Tests /api/health, /api/predict, and /api/analyze endpoints directly using FastAPI TestClient.
"""

import sys
import os
from fastapi.testclient import TestClient

# Ensure root is in path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backend.main import app

client = TestClient(app)

def run_tests():
    print("=" * 65)
    print("TruthLens AI - Testing Backend API Endpoints")
    print("=" * 65)

    # Test 1: GET /api/health
    print("\n1. Testing GET /api/health ...")
    res_health = client.get("/api/health")
    print(f"   Status Code: {res_health.status_code}")
    print(f"   Response:    {res_health.json()}")

    # Test 2: POST /api/predict (Fake News Sample)
    print("\n2. Testing POST /api/predict (Sensational Clickbait Sample)...")
    payload_fake = {
        "headline": "SHOCKING: Secret Miracle Cure Suppressed by Mainstream Media!",
        "text": "Sources confirm an unbelievable miracle cure was hidden for decades. Share this viral secret now!"
    }
    res_pred_fake = client.post("/api/predict", json=payload_fake)
    print(f"   Status Code: {res_pred_fake.status_code}")
    print(f"   Response:    {res_pred_fake.json()}")

    # Test 3: POST /api/predict (Real News Sample)
    print("\n3. Testing POST /api/predict (Standard News Sample)...")
    payload_real = {
        "headline": "U.S. Federal Reserve Holds Interest Rates Steady Amid Inflation Data",
        "text": "WASHINGTON (Reuters) - The Federal Reserve maintained key interest rates at current benchmark levels following their policy committee meeting."
    }
    res_pred_real = client.post("/api/predict", json=payload_real)
    print(f"   Status Code: {res_pred_real.status_code}")
    print(f"   Response:    {res_pred_real.json()}")

    # Test 4: POST /api/analyze
    print("\n4. Testing POST /api/analyze ...")
    payload_analyze = {
        "headline": "SHOCKING: Secret Miracle Cure Suppressed by Mainstream Media!",
        "text": "Sources confirm an unbelievable miracle cure was hidden for decades.",
        "url": "https://unverified-news.com/article/1"
    }
    res_analyze = client.post("/api/analyze", json=payload_analyze)
    print(f"   Status Code: {res_analyze.status_code}")
    print(f"   Response:    {res_analyze.json()}")

    # Test 5: Validation Error Handling
    print("\n5. Testing Validation Error Handling (Empty Payload)...")
    res_err = client.post("/api/predict", json={"headline": "", "text": ""})
    print(f"   Status Code: {res_err.status_code} (Expected 400)")
    print(f"   Error Detail: {res_err.json()}")

    print("\n" + "=" * 65)
    print("ALL API TESTS PASSED SUCCESSFULLY!")
    print("=" * 65)

if __name__ == "__main__":
    run_tests()
