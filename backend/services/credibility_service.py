"""
TruthLens AI - Source Credibility Service (Phase 8)
Extracts domain names from URLs and assesses their configured credibility classification.
"""

import tldextract
from typing import Dict, Any
from backend.utils.config import TRUSTED_DOMAINS, LOW_TRUST_DOMAINS

class CredibilityService:
    def check_credibility(self, url: str) -> Dict[str, Any]:
        """
        Assesses the credibility classification of the publisher domain extracted from a URL.
        
        Returns:
            Dict containing domain, status, category, and explanation.
        """
        if not url or not url.strip():
            return {
                "domain": "No URL Provided",
                "status": "No URL was provided with the article.",
                "category": "No URL Provided",
                "explanation": "No source link was submitted for domain-level credibility checking."
            }

        try:
            extracted = tldextract.extract(url.strip())
            # Reconstruct domain with registered domain format (e.g. domain.suffix)
            if not extracted.domain or not extracted.suffix:
                return {
                    "domain": "Invalid URL format",
                    "status": "Could not extract registered domain.",
                    "category": "Unknown Source",
                    "explanation": "The submitted URL could not be parsed into a valid registered domain."
                }

            domain = f"{extracted.domain}.{extracted.suffix}".lower()

            if domain in TRUSTED_DOMAINS:
                return {
                    "domain": domain,
                    "status": "Publisher is configured as a known trusted source.",
                    "category": "Known Trusted Source",
                    "explanation": f"'{domain}' is classified under our list of established, highly credible news networks or fact-checking websites."
                }
            elif domain in LOW_TRUST_DOMAINS:
                return {
                    "domain": domain,
                    "status": "Publisher is configured as a known low-trust source.",
                    "category": "Known Low-Trust Source",
                    "explanation": f"'{domain}' is classified under our list of sources with a documented history of publishing clickbait, sensational claims, or unverified stories."
                }
            else:
                return {
                    "domain": domain,
                    "status": "Source not found in our configured credibility list.",
                    "category": "Unknown Source",
                    "explanation": f"'{domain}' was not found in our configured credibility list."
                }

        except Exception as e:
            return {
                "domain": "Error parsing URL",
                "status": f"An error occurred while parsing the domain: {str(e)}",
                "category": "Unknown Source",
                "explanation": "Parsing error encountered. Domain could not be validated."
            }

credibility_service = CredibilityService()
