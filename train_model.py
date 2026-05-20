"""
AI-Based Phishing URL Detection System - Training Script

This script trains a Machine Learning model (Random Forest Classifier) 
to classify URLs as SAFE (0) or PHISHING (1). It extracts 7 visual and 
structural features from each URL, trains the model, and saves the trained 
classifier as 'phishing_model.pkl'.
"""

import os
import pickle
import pandas as pd
import numpy as np
from urllib.parse import urlparse
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# ==========================================
# STEP 1: FEATURE EXTRACTION FUNCTION
# ==========================================
def extract_features(url):
    """
    Extracts 7 structural and lexical features from a given URL string.
    These features serve as indicators for phishing patterns.
    """
    features = {}
    
    # Standardize the URL (ensure it starts with http or https for parsing)
    url_lower = url.lower().strip()
    if not url_lower.startswith('http://') and not url_lower.startswith('https://'):
        parsed_url = urlparse('http://' + url)
    else:
        parsed_url = urlparse(url)
    
    # Feature 1: URL Length (Phishing URLs are often very long to mask malicious parts)
    features['url_length'] = len(url)
    
    # Feature 2: Number of dots in the URL (Phishing URLs often have multiple subdomains or domains)
    features['dots_count'] = url.count('.')
    
    # Feature 3: Presence of '@' symbol (If present, everything before '@' is ignored by browsers, redirecting users)
    features['has_at'] = 1 if '@' in url else 0
    
    # Feature 4: Presence of '-' (Hyphen) in domain (Phishing sites often mimic brand names like 'secure-paypal.com')
    features['has_dash'] = 1 if '-' in url else 0
    
    # Feature 5: HTTPS protocol usage (Legitimate websites almost always use secure HTTPS)
    features['is_https'] = 1 if url_lower.startswith('https://') else 0
    
    # Feature 6: Subdomains Count
    # e.g., 'mail.google.com' -> hostname: 'mail.google.com' -> parts: ['mail', 'google', 'com'] -> 1 subdomain
    hostname = parsed_url.hostname or ''
    parts = hostname.split('.')
    # If standard domain (e.g. google.com), parts length is 2, subdomains = 0
    features['subdomains_count'] = max(0, len(parts) - 2)
    
    # Feature 7: Suspicious Keywords Count (Common bait words used to trick users)
    suspicious_words = ['login', 'verify', 'bank', 'secure', 'update', 'account', 'signin']
    features['suspicious_count'] = sum(1 for word in suspicious_words if word in url_lower)
    
    return features

# ==========================================
# MAIN EXECUTION
# ==========================================
if __name__ == '__main__':
    print("=" * 60)
    print("   AI-Based Phishing URL Detection System: Training Phase   ")
    print("=" * 60)
    
    # Check if dataset exists
    dataset_path = os.path.join('dataset', 'phishing.csv')
    if not os.path.exists(dataset_path):
        print(f"Error: Dataset not found at {dataset_path}!")
        exit(1)
        
    print(f"[*] Loading dataset from '{dataset_path}'...")
    df = pd.read_csv(dataset_path)
    print(f"[+] Loaded {len(df)} URLs successfully.")
    
    # Extract features for all URLs in the dataset
    print("[*] Extracting features from URLs...")
    feature_list = []
    for index, row in df.iterrows():
        feat = extract_features(row['url'])
        feat['label'] = row['label'] # Append the target label (0 = Safe, 1 = Phishing)
        feature_list.append(feat)
        
    # Convert list of dicts to a Pandas DataFrame
    dataset = pd.DataFrame(feature_list)
    
    # Split into features (X) and target label (y)
    X = dataset.drop(columns=['label'])
    y = dataset['label']
    
    print("\n[*] Feature Matrix (First 5 Rows):")
    print(X.head())
    
    # Split the dataset into Training (80%) and Testing (20%) sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # ==========================================
    # STEP 2: ML MODEL SELECTION & TRAINING
    # ==========================================
    print("\n[*] Initializing Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    
    print("[*] Training the ML model...")
    model.fit(X_train, y_train)
    print("[+] Model training completed.")
    
    # ==========================================
    # STEP 3: MODEL EVALUATION
    # ==========================================
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print("\n" + "=" * 40)
    print(f"MODEL PERFORMANCE METRICS:")
    print(f"Accuracy: {accuracy * 100:.2f}%")
    print("=" * 40)
    print(classification_report(y_test, y_pred, target_names=['Legitimate (SAFE)', 'PHISHING']))
    
    # ==========================================
    # STEP 4: SAVE THE MODEL
    # ==========================================
    model_filename = 'phishing_model.pkl'
    print(f"\n[*] Saving trained model to '{model_filename}'...")
    with open(model_filename, 'wb') as file:
        pickle.dump(model, file)
    print("[+] Model saved successfully! Ready for Flask integration.")
    print("=" * 60)
