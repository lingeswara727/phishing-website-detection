import os
import re
import pickle
import numpy as np
import pandas as pd
from urllib.parse import urlparse
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# simple feature extraction from URL text
def extract_features(url):
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url

    parsed = urlparse(url)
    hostname = parsed.netloc
    path = parsed.path

    url_length = len(url)
    has_at = 1 if '@' in url else 0
    uses_https = 1 if url.lower().startswith('https://') else 0
    dot_count = url.count('.')
    hyphen_count = url.count('-')

    suspicious_keywords = [
        'login', 'secure', 'account', 'verify', 'update',
        'bank', 'free', 'paypal', 'webscr', 'confirm'
    ]
    suspicious_count = sum(1 for kw in suspicious_keywords if kw in url.lower())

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


def main():
    data_path = os.path.join('data', 'phishing_dataset.csv')
    df = pd.read_csv(data_path)

    print('Dataset loaded:', df.shape)
    print(df.head(), '\n')

    X = np.array([extract_features(u) for u in df['url']])
    y = df['label'].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f'Validation accuracy: {accuracy:.3f}')

    model_path = os.path.join('models', 'phishing_model.pkl')
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    print('Saved model to', model_path)


if __name__ == '__main__':
    main()
