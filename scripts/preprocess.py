"""
TruthLens AI - Data Preprocessing & Splitting Script (Phase 4)
Loads raw Kaggle dataset, labels Fake (0) vs Real (1), cleans combined title + text,
and performs an 80/20 stratified split to prevent data leakage.
"""

import os
import sys
import pandas as pd
from sklearn.model_selection import train_test_split

# Ensure backend modules can be imported
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backend.utils.text_cleaner import combine_headline_and_body

def load_and_preprocess_data():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fake_path = os.path.join(project_root, "data", "raw", "Fake.csv")
    true_path = os.path.join(project_root, "data", "raw", "True.csv")

    if not os.path.exists(fake_path) or not os.path.exists(true_path):
        raise FileNotFoundError(f"Raw data files not found in {os.path.join(project_root, 'data', 'raw')}. Please run Phase 3 download script first.")

    print("Step 1: Loading raw dataset CSV files...")
    df_fake = pd.read_csv(fake_path)
    df_true = pd.read_csv(true_path)

    # 1. Assign explicit binary labels
    # 0 = Fake / Misinformation
    # 1 = Real / Verified News
    df_fake['label'] = 0
    df_true['label'] = 1

    print(f"   - Loaded Fake articles: {len(df_fake):,}")
    print(f"   - Loaded Real articles: {len(df_true):,}")

    # 2. Combine into single DataFrame
    print("\nStep 2: Combining datasets...")
    df_combined = pd.concat([df_fake, df_true], ignore_index=True)

    # Fill NaN values in title or text with empty string
    df_combined['title'] = df_combined['title'].fillna('')
    df_combined['text'] = df_combined['text'].fillna('')

    # 3. Clean and merge headline + article body text
    print("\nStep 3: Cleaning text and combining headline + article body...")
    df_combined['combined_text'] = df_combined.apply(
        lambda row: combine_headline_and_body(row['title'], row['text']), axis=1
    )

    # 4. Remove any samples that resulted in empty text
    df_combined = df_combined[df_combined['combined_text'].str.strip() != ''].copy()

    # Total combined stats
    total_count = len(df_combined)
    fake_count = (df_combined['label'] == 0).sum()
    real_count = (df_combined['label'] == 1).sum()

    print(f"   - Total Cleaned Articles: {total_count:,}")
    print(f"   - Fake (Label 0):         {fake_count:,} ({fake_count/total_count*100:.2f}%)")
    print(f"   - Real (Label 1):         {real_count:,} ({real_count/total_count*100:.2f}%)")

    # 5. Stratified 80/20 Train/Test Split
    print("\nStep 4: Performing 80% Train / 20% Test Stratified Split...")
    X = df_combined['combined_text']
    y = df_combined['label']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Print class proportions before and after split
    print("\n--- CLASS DISTRIBUTION REPORT ---")
    print(f"Training Set  (80%): {len(X_train):,} samples")
    print(f"  - Fake (0): {(y_train == 0).sum():,} ({(y_train == 0).mean()*100:.2f}%)")
    print(f"  - Real (1): {(y_train == 1).sum():,} ({(y_train == 1).mean()*100:.2f}%)")

    print(f"Testing Set   (20%): {len(X_test):,} samples")
    print(f"  - Fake (0): {(y_test == 0).sum():,} ({(y_test == 0).mean()*100:.2f}%)")
    print(f"  - Real (1): {(y_test == 1).sum():,} ({(y_test == 1).mean()*100:.2f}%)")

    return X_train, X_test, y_train, y_test

if __name__ == "__main__":
    load_and_preprocess_data()
