"""
TruthLens AI - Model Training & Evaluation Pipeline (Phase 4)
Trains TF-IDF Vectorizer (fit only on training data) + Logistic Regression Classifier.
Evaluates accuracy, precision, recall, F1 score, confusion matrix, and saves model artifacts.
"""

import os
import sys
import json
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Ensure preprocess module can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from preprocess import load_and_preprocess_data

def train_and_evaluate_model():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    models_dir = os.path.join(project_root, "models")
    os.makedirs(models_dir, exist_ok=True)

    print("=" * 70)
    print("TruthLens AI - Phase 4: Model Pipeline Training")
    print("=" * 70)

    # 1. Load Preprocessed Stratified Data
    X_train, X_test, y_train, y_test = load_and_preprocess_data()

    # 2. Vectorize Text using TF-IDF (CRITICAL: Fit ONLY on training set to prevent data leakage)
    print("\nStep 5: Fitting TF-IDF Vectorizer ONLY on Training Set...")
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),     # Unigrams and Bigrams
        max_features=10000,     # Limit to top 10,000 informative features
        min_df=3,              # Require word to appear in at least 3 documents
        sublinear_tf=True       # Apply logarithmic scaling to term frequency
    )

    # Fit and transform training text
    X_train_vec = vectorizer.fit_transform(X_train)
    # Transform test text using ALREADY-FITTED vectorizer
    X_test_vec = vectorizer.transform(X_test)

    vocab_size = len(vectorizer.get_feature_names_out())
    print(f"   [+] TF-IDF Vocabulary Size: {vocab_size:,} features")
    print(f"   [+] Training Matrix Shape: {X_train_vec.shape}")
    print(f"   [+] Testing Matrix Shape:  {X_test_vec.shape}")

    # 3. Train Logistic Regression Baseline Classifier
    print("\nStep 6: Training Logistic Regression Classifier...")
    model = LogisticRegression(
        max_iter=1000,
        C=1.0,
        random_state=42
    )
    model.fit(X_train_vec, y_train)
    print("   [+] Model training complete.")

    # 4. Evaluate Model on Test Data
    print("\nStep 7: Evaluating Model Performance on Unseen Test Data...")
    y_pred = model.predict(X_test_vec)

    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    print("\n" + "=" * 70)
    print("MODEL EVALUATION RESULTS")
    print("=" * 70)
    print(f"   - Training Samples  : {len(X_train):,}")
    print(f"   - Testing Samples   : {len(X_test):,}")
    print(f"   - Vocabulary Size   : {vocab_size:,} features")
    print(f"   - Accuracy          : {acc:.4f} ({acc*100:.2f}%)")
    print(f"   - Precision         : {prec:.4f} ({prec*100:.2f}%)")
    print(f"   - Recall            : {rec:.4f} ({rec*100:.2f}%)")
    print(f"   - F1-Score          : {f1:.4f} ({f1*100:.2f}%)")
    print("\nConfusion Matrix (Rows = Actual, Cols = Predicted):")
    print("                    Predicted Fake (0)    Predicted Real (1)")
    print(f"   Actual Fake (0)  {cm[0][0]:<20}  {cm[0][1]:<20}")
    print(f"   Actual Real (1)  {cm[1][0]:<20}  {cm[1][1]:<20}")

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["Fake (0)", "Real (1)"]))

    # 5. Save Model and Vectorizer Artifacts
    print("\nStep 8: Saving Trained Artifacts...")
    model_path = os.path.join(models_dir, "fake_news_model.pkl")
    vectorizer_path = os.path.join(models_dir, "tfidf_vectorizer.pkl")
    config_path = os.path.join(models_dir, "prep_config.json")

    joblib.dump(model, model_path)
    joblib.dump(vectorizer, vectorizer_path)

    config_data = {
        "max_features": 10000,
        "ngram_range": [1, 2],
        "min_df": 3,
        "labels": {"0": "Fake", "1": "Real"},
        "accuracy": acc,
        "f1_score": f1
    }

    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config_data, f, indent=2)

    print(f"   [+] Saved Model:      {model_path}")
    print(f"   [+] Saved Vectorizer: {vectorizer_path}")
    print(f"   [+] Saved Config:     {config_path}")
    print("=" * 70)

if __name__ == "__main__":
    train_and_evaluate_model()
