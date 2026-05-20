# Phishing Website Detection System

## Project Overview
This project is a beginner-friendly phishing website detection system built using Python, Flask, and machine learning. The goal is to classify URLs as phishing or legitimate using URL-based features and a Random Forest model.

This repository includes:
- A dataset of URLs in CSV format
- A Jupyter Notebook for training and evaluating the model
- A Flask web app for user input and prediction
- A simple HTML/CSS frontend for demonstration
- Saved model using pickle

## Folder Structure
```
cyber project/
├── app/
│   ├── app.py
│   ├── static/
│   │   └── css/
│   │       └── style.css
│   └── templates/
│       ├── index.html
│       └── result.html
├── data/
│   └── phishing_dataset.csv
├── models/
│   └── phishing_model.pkl
├── notebooks/
│   └── phishing_model_training.ipynb
├── docs/
│   ├── deployment_steps.md
│   ├── hr_explanation.md
│   ├── linkedin_description.md
│   ├── technical_explanation.md
│   ├── viva_questions_answers.md
│   ├── presentation_summary.md
│   ├── common_bugs_fixes.md
│   └── resume_description.md
├── requirements.txt
├── train_model.py
└── .gitignore
```

## Dataset Explanation
The dataset is stored in `data/phishing_dataset.csv` and contains two columns:
- `url`: the website URL to analyze
- `label`: the target class (`0` for legitimate, `1` for phishing)

This dataset is intentionally small and illustrative. It is designed for internship-level practice in URL feature extraction, not for deployment in a production security system.

## Feature Extraction
The model uses the following URL features:
- URL length
- Presence of `@` symbol
- Use of `https` protocol
- Number of dots in the URL
- Number of hyphens
- Suspicious keywords like `login`, `secure`, `verify`, `bank`, `paypal`
- Use of IP address in the domain

## Model Training
The training process is implemented in `notebooks/phishing_model_training.ipynb` and also reproducible by running `train_model.py`.

Steps:
1. Load the CSV dataset
2. Extract features from each URL
3. Split data into training and test sets using `train_test_split`
4. Train a Random Forest classifier
5. Evaluate using `accuracy_score`
6. Save the trained model with `pickle`

## Flask Integration
The Flask app is in `app/app.py`. It loads the saved `phishing_model.pkl` and provides a web interface:
- `GET /` to enter a URL
- `POST /predict` to classify the URL and show confidence

## Running the App
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Train the model:
   ```bash
   python train_model.py
   ```
3. Start the Flask app:
   ```bash
   python app/app.py
   ```
4. Open the browser at `http://127.0.0.1:5000`

## Future Enhancements
- Add more URL features such as redirection checks and domain age
- Expand the training dataset with real phishing data
- Deploy the app to a cloud platform like Heroku or AWS
- Add user account history and logging

## Internship Skills Highlight
This project demonstrates practical skills in:
- Python programming
- Data analysis with Pandas and NumPy
- Machine learning with scikit-learn
- Web development with Flask
- Cybersecurity reasoning for phishing detection
- Model serialization with pickle
