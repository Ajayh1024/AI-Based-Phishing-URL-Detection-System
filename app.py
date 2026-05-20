import os
import pickle
import pandas as pd
from flask import Flask, request, jsonify, render_template
from urllib.parse import urlparse

app = Flask(__name__)

# ==========================================
# STEP 1: LOAD THE TRAINED ML MODEL
# ==========================================
MODEL_PATH = 'phishing_model.pkl'

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"[-] Trained model file '{MODEL_PATH}' not found! "
        "Please run 'train_model.py' first to train and save the model."
    )

print(f"[*] Loading Machine Learning model from '{MODEL_PATH}'...")
with open(MODEL_PATH, 'rb') as file:
    model = pickle.load(file)
print("[+] Model loaded successfully. Server ready!")

# ==========================================
# STEP 2: FEATURE EXTRACTION LOGIC
# ==========================================
def extract_features(url):
    """
    Extracts the exact 7 structural features from a URL.
    NOTE: The features must be extracted in the exact order and format
    as they were during model training.
    """
    features = {}
    
    # Standardize URL formatting
    url_lower = url.lower().strip()
    if not url_lower.startswith('http://') and not url_lower.startswith('https://'):
        parsed_url = urlparse('http://' + url)
    else:
        parsed_url = urlparse(url)
        
    # Feature 1: URL Length
    features['url_length'] = len(url)
    
    # Feature 2: Number of dots
    features['dots_count'] = url.count('.')
    
    # Feature 3: Presence of '@' symbol
    features['has_at'] = 1 if '@' in url else 0
    
    # Feature 4: Presence of '-' (Hyphen)
    features['has_dash'] = 1 if '-' in url else 0
    
    # Feature 5: HTTPS protocol usage
    features['is_https'] = 1 if url_lower.startswith('https://') else 0
    
    # Feature 6: Subdomains Count
    hostname = parsed_url.hostname or ''
    parts = hostname.split('.')
    features['subdomains_count'] = max(0, len(parts) - 2)
    
    # Feature 7: Suspicious Keywords Count
    suspicious_words = ['login', 'verify', 'bank', 'secure', 'update', 'account', 'signin']
    features['suspicious_count'] = sum(1 for word in suspicious_words if word in url_lower)
    
    return features

# ==========================================
# STEP 3: FLASK ROUTES
# ==========================================

@app.route('/')
def home():
    """
    GET Route: Serves the primary web dashboard.
    """
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """
    POST Route: Receives a URL, extracts features, performs prediction using 
    the loaded Random Forest classifier, and returns the result as JSON.
    """
    try:
        # Get data from request (supports both JSON payload and Form submission)
        if request.is_json:
            data = request.get_json()
            url = data.get('url', '')
        else:
            url = request.form.get('url', '')

        # Input validation
        if not url or url.strip() == "":
            return jsonify({
                'success': False,
                'error': 'Please enter a valid website URL!'
            }), 400

        url = url.strip()

        # 1. Extract features from the URL
        features = extract_features(url)

        # 2. Convert features to a Pandas DataFrame in the exact training format
        # Features: url_length, dots_count, has_at, has_dash, is_https, subdomains_count, suspicious_count
        features_df = pd.DataFrame([features])

        # 3. Make Prediction
        # prediction: array containing [0] for safe, [1] for phishing
        prediction = model.predict(features_df)[0]
        
        # 4. Get Prediction Probability (Confidence)
        # predict_proba returns [[probability_of_0, probability_of_1]]
        probabilities = model.predict_proba(features_df)[0]
        
        if prediction == 1:
            result = 'PHISHING WEBSITE'
            confidence = float(probabilities[1]) * 100
        else:
            result = 'SAFE WEBSITE'
            confidence = float(probabilities[0]) * 100

        # Formulate a helpful explanation list for each feature to return to the UI
        detailed_features = [
            {
                'name': 'URL Length',
                'value': features['url_length'],
                'status': 'Suspicious (Very Long)' if features['url_length'] > 75 else 'Normal',
                'description': 'Phishing links are often extremely long (75+ characters) to hide complex or fake domain names.',
                'icon': 'fa-text-width'
            },
            {
                'name': 'Dots Count',
                'value': features['dots_count'],
                'status': 'Suspicious (Multiple Dots)' if features['dots_count'] >= 3 else 'Normal',
                'description': 'Multiple dots suggest deep, multi-level subdomains, which are frequently used to confuse users.',
                'icon': 'fa-ellipsis-h'
            },
            {
                'name': 'Presence of "@"',
                'value': 'Yes' if features['has_at'] == 1 else 'No',
                'status': 'DANGEROUS' if features['has_at'] == 1 else 'Normal',
                'description': 'The "@" symbol causes the browser to ignore everything before it, silently redirecting to the destination after the symbol.',
                'icon': 'fa-at'
            },
            {
                'name': 'Presence of "-" (Hyphen)',
                'value': 'Yes' if features['has_dash'] == 1 else 'No',
                'status': 'Suspicious' if features['has_dash'] == 1 else 'Normal',
                'description': 'Phishing domains often use hyphens to mimic authentic brand names (e.g., netflix-update-verify.com).',
                'icon': 'fa-minus'
            },
            {
                'name': 'Secure Connection (HTTPS)',
                'value': 'HTTPS (Secure)' if features['is_https'] == 1 else 'HTTP (Insecure)',
                'status': 'Normal' if features['is_https'] == 1 else 'DANGEROUS (No SSL)',
                'description': 'HTTPS encrypts connection. Phishing pages often run on insecure HTTP protocol to avoid certificate registration.',
                'icon': 'fa-lock' if features['is_https'] == 1 else 'fa-unlock'
            },
            {
                'name': 'Subdomains Count',
                'value': features['subdomains_count'],
                'status': 'Suspicious (Subdomain Abuse)' if features['subdomains_count'] >= 2 else 'Normal',
                'description': 'Legitimate websites usually have 0-1 subdomains. Phishing sites abuse subdomains to embed legitimate brand names.',
                'icon': 'fa-sitemap'
            },
            {
                'name': 'Suspicious Keywords',
                'value': features['suspicious_count'],
                'status': 'CRITICAL WARNING' if features['suspicious_count'] >= 1 else 'Normal',
                'description': f"Found keywords targeting phishing baits like: login, verify, bank, secure, update, account, signin.",
                'icon': 'fa-key'
            }
        ]

        # 5. Return JSON payload to the UI
        return jsonify({
            'success': True,
            'url': url,
            'prediction': result,
            'confidence': round(confidence, 2),
            'raw_features': features,
            'feature_breakdown': detailed_features
        })

    except Exception as e:
        print(f"[-] Error processing prediction request: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'An internal server error occurred: {str(e)}'
        }), 500

# ==========================================
# START THE SERVER
# ==========================================
if __name__ == '__main__':
    # Running Flask server on port 5000 in debug mode for easy development
    print("=" * 60)
    print("   AI-Based Phishing URL Detection System: Flask Running   ")
    print("   Access Dashboard at: http://127.0.0.1:5000             ")
    print("=" * 60)
    app.run(host='127.0.0.1', port=5000, debug=True)
