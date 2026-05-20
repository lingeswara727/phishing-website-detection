# 5-Minute Technical Explanation

## 1. Problem Statement
Phishing websites try to steal credentials by mimicking legitimate sites. The goal is to create a system that predicts whether a URL is malicious or safe based on URL text features.

## 2. Dataset and Preprocessing
- The dataset is stored in `data/phishing_dataset.csv` with `url` and `label` columns.
- Each URL is converted into numeric features:
  - URL length
  - presence of `@`
  - whether it uses HTTPS
  - number of dots
  - hyphen usage
  - suspicious keyword count
  - IP address usage in the host

## 3. Model Training
- I used `train_test_split` to reserve 25% of the data for testing.
- A `RandomForestClassifier` was chosen because it handles mixed numeric features well and is easy to explain.
- I used `accuracy_score` to evaluate the model on test data.
- The trained model is stored with `pickle` at `models/phishing_model.pkl`.

## 4. Flask Integration
- `app/app.py` loads the pickle model at startup.
- The frontend accepts a user URL and sends it to `/predict`.
- The prediction route extracts features the same way as training, then predicts and returns a confidence score.
- The UI shows whether a URL is phishing or legitimate and why it may look suspicious.

## 5. Cybersecurity Reasoning
- URLs with `@` or numeric IP addresses are often phishing tricks.
- Suspicious keywords like `login`, `secure`, and `verify` appear frequently in fake login pages.
- Count-based features like dots and hyphens help capture deceptive domain names.
- The model is a simple first-step detector, suitable for an internship project where the focus is on understanding the feature-based classification approach.
