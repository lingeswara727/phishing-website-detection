import os
import re
import pickle
from urllib.parse import urlparse
from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'phishing_model.pkl')

# Load the trained model once when the app starts
with open(MODEL_PATH, 'rb') as model_file:
    model = pickle.load(model_file)


def extract_features(url):
    # If the user omits the scheme, assume http for feature extraction
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url

    parsed = urlparse(url)
    hostname = parsed.netloc

    url_length = len(url)
    has_at = 1 if '@' in url else 0
    uses_https = 1 if url.lower().startswith('https://') else 0
    dot_count = url.count('.')
    hyphen_count = url.count('-')

    suspicious_keywords = [
        'login', 'secure', 'account', 'verify', 'update', 'bank',
        'free', 'paypal', 'webscr', 'confirm'
    ]
    suspicious_count = sum(1 for keyword in suspicious_keywords if keyword in url.lower())

    ip_pattern = re.compile(r'(\d{1,3}\.){3}\d{1,3}')
    uses_ip = 1 if ip_pattern.search(hostname) else 0

    return [
        url_length,
        has_at,
        uses_https,
        dot_count,
        hyphen_count,
        suspicious_count,
        uses_ip,
    ]


def predict_url(url):
    features = extract_features(url)
    probability = model.predict_proba([features])[0][1]
    score = round(probability * 100, 2)
    label = 'Phishing' if probability >= 0.5 else 'Legitimate'

    return {
        'label': label,
        'confidence': score,
        'features': {
            'URL Length': features[0],
            'Contains @': 'Yes' if features[1] else 'No',
            'Uses HTTPS': 'Yes' if features[2] else 'No',
            'Dot Count': features[3],
            'Hyphen Count': features[4],
            'Suspicious Keywords': features[5],
            'IP Address in Domain': 'Yes' if features[6] else 'No',
        },
    }


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    url = request.form.get('url_text', '').strip()
    if not url:
        return render_template('index.html', error='Please enter a URL to analyze.')

    result = predict_url(url)
    return render_template('result.html', url=url, result=result)


if __name__ == '__main__':
    app.run(debug=True)
