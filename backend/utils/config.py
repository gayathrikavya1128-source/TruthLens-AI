"""
TruthLens AI - Configuration for Source Credibility (Phase 8)
Defines domain classification lists.
"""

TRUSTED_DOMAINS = {
    "reuters.com",
    "apnews.com",
    "nytimes.com",
    "bbc.com",
    "bbc.co.uk",
    "snopes.com",
    "factcheck.org",
    "politifact.com"
}

LOW_TRUST_DOMAINS = {
    "unverified-viral-news-daily.org",
    "fake-news-underground.net",
    "clickbait-central.com",
    "infowars.com",
    "nationalenquirer.com"
}
