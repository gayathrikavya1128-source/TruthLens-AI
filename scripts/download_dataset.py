"""
TruthLens AI - Dataset Download & Setup Script (Phase 3)
Fetches the official Kaggle Fake and Real News Dataset (by Clément Bisaillon)
using kagglehub and copies original CSV files into data/raw/ without modifying raw data.
"""

import os
import shutil
import pandas as pd
import kagglehub

def setup_and_inspect_dataset():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_data_dir = os.path.join(project_root, "data", "raw")
    os.makedirs(raw_data_dir, exist_ok=True)

    print("=" * 70)
    print("TruthLens AI - Phase 3: Dataset Download & Initial Inspection")
    print("=" * 70)

    # 1. Fetch official dataset via kagglehub
    print("\n1. Fetching official 'clmentbisaillon/fake-and-real-news-dataset'...")
    download_path = kagglehub.dataset_download("clmentbisaillon/fake-and-real-news-dataset")
    print(f"   Downloaded to cache: {download_path}")

    # 2. Copy original CSV files to project data/raw/ directory
    print("\n2. Copying raw datasets to project directory (data/raw/)...")
    fake_src = os.path.join(download_path, "Fake.csv")
    true_src = os.path.join(download_path, "True.csv")

    fake_dest = os.path.join(raw_data_dir, "Fake.csv")
    true_dest = os.path.join(raw_data_dir, "True.csv")

    shutil.copy2(fake_src, fake_dest)
    shutil.copy2(true_src, true_dest)

    print(f"   [+] Saved Fake news dataset: {fake_dest}")
    print(f"   [+] Saved Real news dataset: {true_dest}")

    # 3. Inspect Raw Datasets using pandas
    print("\n" + "=" * 70)
    print("DATASET INSPECTION RESULTS")
    print("=" * 70)

    # Read Fake.csv
    df_fake = pd.read_csv(fake_dest)
    df_true = pd.read_csv(true_dest)

    fake_size_mb = os.path.getsize(fake_dest) / (1024 * 1024)
    true_size_mb = os.path.getsize(true_dest) / (1024 * 1024)

    print(f"\nFILE 1: Fake.csv")
    print(f"   - Location:           {fake_dest}")
    print(f"   - File Size:          {fake_size_mb:.2f} MB")
    print(f"   - Number of Rows:     {len(df_fake):,}")
    print(f"   - Columns:            {list(df_fake.columns)}")
    print(f"   - Missing Values:     {df_fake.isnull().sum().to_dict()}")

    print(f"\nFILE 2: True.csv")
    print(f"   - Location:           {true_dest}")
    print(f"   - File Size:          {true_size_mb:.2f} MB")
    print(f"   - Number of Rows:     {len(df_true):,}")
    print(f"   - Columns:            {list(df_true.columns)}")
    print(f"   - Missing Values:     {df_true.isnull().sum().to_dict()}")

    # Combined summary
    total_samples = len(df_fake) + len(df_true)
    print("\n" + "-" * 70)
    print("SUMMARY METRICS")
    print("-" * 70)
    print(f"   - Total News Articles : {total_samples:,}")
    print(f"   - Fake News Samples   : {len(df_fake):,} ({len(df_fake)/total_samples*100:.1f}%)")
    print(f"   - Real News Samples   : {len(df_true):,} ({len(df_true)/total_samples*100:.1f}%)")
    print(f"   - Class Balance       : Well-balanced binary dataset")
    print("=" * 70)

if __name__ == "__main__":
    setup_and_inspect_dataset()
