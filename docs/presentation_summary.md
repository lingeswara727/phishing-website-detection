# Internship Presentation Summary

## Slide 1: Project Introduction
- Title: Phishing Website Detection System
- Goal: classify URLs as phishing or legitimate using machine learning and URL analysis.

## Slide 2: Why this project?
- Phishing is one of the most common cyber threats.
- URL patterns often reveal suspicious behavior.
- This is a practical, internship-level security project.

## Slide 3: Dataset and Features
- Dataset: `data/phishing_dataset.csv`
- Features extracted from URLs:
  - URL length
  - `@` symbol
  - HTTPS usage
  - dot count
  - hyphen count
  - suspicious keywords
  - IP address usage

## Slide 4: Model Training
- Used `RandomForestClassifier`
- Split data with `train_test_split`
- Evaluated with `accuracy_score`
- Saved model with `pickle`

## Slide 5: Web App Demo
- Built a Flask interface in `app/app.py`
- Frontend uses modern HTML/CSS
- User enters a URL and sees phishing/legitimate decision and confidence score

## Slide 6: Future Work
- Add more URL and page-based features
- Use more data from real phishing repositories
- Deploy the app to a cloud platform
