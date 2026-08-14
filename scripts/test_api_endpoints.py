import json
import urllib.request

def run_api_tests():
    url = "http://127.0.0.1:8080/api/analyze"
    headers = {"Content-Type": "application/json"}

    test_cases = [
        {
            "name": "TEST 1: Highly repetitive / formulaic text",
            "payload": {
                "headline": "BREAKING: Secret Medical Discovery Suppressed",
                "text": "Sources confirm an unbelievable breakthrough. This incredible discovery changes everything. Experts say this amazing development will transform the future. This groundbreaking result is truly unprecedented.",
                "url": "https://unverified-viral-news-daily.org/article/9928"
            }
        },
        {
            "name": "TEST 2: Natural varied text",
            "payload": {
                "headline": "U.S. Fed Policy Committee Decides Interest Rates",
                "text": "During the late afternoon meeting, the committee debated several proposals for the park renovation project. A few members expressed concern regarding the proposed budget increases, suggesting that we should instead focus on basic repairs first. Others felt strongly that a complete overhaul was necessary to attract tourism, pointing to successful revitalization efforts in neighboring towns.",
                "url": "https://reuters.com/article/1"
            }
        },
        {
            "name": "TEST 3: Very short text (under 15 words)",
            "payload": {
                "headline": "Miracle Cure Found",
                "text": "Miracle cure hidden for decades by corrupt doctors.",
                "url": ""
            }
        }
    ]

    print("=" * 80)
    print("TruthLens AI - Phase 11 Live API Endpoint Tests")
    print("=" * 80)

    for tc in test_cases:
        print(f"\nRunning {tc['name']}...")
        req_data = json.dumps(tc["payload"]).encode("utf-8")
        req = urllib.request.Request(url, data=req_data, headers=headers, method="POST")

        try:
            with urllib.request.urlopen(req) as res:
                response_body = res.read().decode("utf-8")
                response_json = json.loads(response_body)
                print(f"  Status Code: {res.status}")
                print(f"  Prediction:  {response_json.get('prediction')}")
                print(f"  Confidence:  {response_json.get('confidence')}%")
                print(f"  Risk Score:  {response_json.get('risk_score')}")
                print(f"  AI Estimate: {json.dumps(response_json.get('ai_generation_estimate'), indent=4)}")
        except Exception as e:
            print(f"  HTTP Request failed: {e}")

if __name__ == "__main__":
    run_api_tests()
