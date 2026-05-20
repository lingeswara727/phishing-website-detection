# Common Bugs and Fixes

## 1. `FileNotFoundError` when loading the dataset or model
- Cause: running the script from the wrong directory.
- Fix: make sure you run commands from the project root, or use full paths.

## 2. Flask app fails because model file is missing
- Cause: `models/phishing_model.pkl` is not created before starting the web app.
- Fix: run `python train_model.py` first.

## 3. URL prediction gives error for missing scheme
- Cause: user entered `www.example.com` without `http://` or `https://`.
- Fix: the code appends `http://` if no scheme is present before feature extraction.

## 4. Low accuracy after training
- Cause: dataset is too small and synthetic.
- Fix: use a larger real dataset, add more URL features, and tune model parameters.

## 5. CSS not loading in Flask
- Cause: wrong static file path or browser caching.
- Fix: verify `link rel="stylesheet" href="/static/css/style.css"` and refresh the browser.
