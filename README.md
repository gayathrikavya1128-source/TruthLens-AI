# TruthLens AI – Explainable Fake News Detector

> *"See the signals. Verify the story."*

TruthLens AI is an open educational web application that analyzes news articles and estimates whether they are **REAL**, **LIKELY REAL**, **UNCERTAIN**, **LIKELY FAKE**, or **FAKE**. 

Instead of operating as an opaque "black-box" classifier, TruthLens AI prioritizes **Explainability and Trust** by highlighting influential linguistic terms, evaluating source domain credibility, generating transparent risk scores (0–100), and guiding users to reputable fact-checking platforms.

---

## 🌟 Key Features

1. **Explainable AI Analysis**: Visualizes TF-IDF + Logistic Regression feature weights with color-coded suspicious text highlights.
2. **Transparent Risk Score (0–100)**: Maps confidence and textual indicators to LOW, MEDIUM, HIGH, or VERY HIGH risk levels.
3. **Source Credibility Evaluation**: Domain extraction and publisher verification metadata.
4. **Fact-Check Guidance**: Direct search links to independent platforms (Snopes, PolitiFact, FactCheck.org).
5. **Multilingual Dashboard UI**: Frontend support for English, Tamil (தமிழ்), and Hindi (हिन्दी).
6. **Experimental AI Text Estimator**: Writing style variance indicator for synthetic text characteristics.

---

## 📁 Project Structure

```
TruthLens-AI/
├── backend/                  # FastAPI Application (Phase 5)
├── data/                     # Dataset storage directory (Phase 3)
├── frontend/                 # Responsive SaaS Dashboard UI (Phase 1)
│   ├── index.html            # Homepage / Feature Overview
│   ├── analyze.html          # Interactive Analysis Studio
│   ├── about.html            # Mission, Ethics & Principles
│   ├── how-it-works.html     # ML Pipeline Explanation
│   ├── model.html            # Model Card & Performance Metrics
│   ├── css/
│   │   └── style.css         # CSS Design System
│   └── js/
│       ├── app.js            # UI Controller
│       └── i18n.js           # Multilingual Engine (En/Ta/Hi)
├── models/                   # Saved TF-IDF Vectorizer & Logistic Regression model (Phase 4)
├── scripts/                  # Dataset download & model training scripts (Phases 3 & 4)
├── requirements.txt          # Python project dependencies
├── .gitignore                # Git exclusions
└── README.md                 # Project documentation
```

---

## 🚀 Phase 1 Quick Start (Frontend Preview)

To view the Phase 1 static frontend UI in your web browser:

### Option A: Direct Browser Opening
Simply double-click `frontend/index.html` or drag it into any web browser (Chrome, Edge, Firefox).

### Option B: Local HTTP Server (Python)
Run the following command from the root directory:
```bash
python -m http.server 8000 --directory frontend
```
Then open your browser to [http://localhost:8000](http://localhost:8000).

---

## ⚠️ Important Educational Limitations

- **Model Assessment, Not Ground Truth**: Machine learning predictions are based on statistical language patterns, not physical fact-checking.
- **English Language Support**: The ML classification pipeline supports English articles.
- **Experimental AI Estimator**: Writing style analysis is a heuristic estimate and cannot reliably prove authorship.
