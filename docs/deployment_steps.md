# Deployment Steps

1. Install the project requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Train the model locally:
   ```bash
   python train_model.py
   ```
3. Start the Flask server:
   ```bash
   python app/app.py
   ```
4. Open the browser at `http://127.0.0.1:5000`.

## Optional deployment to a cloud platform
- Add `Procfile` and `runtime.txt` for Heroku.
- Use a WSGI server like `gunicorn` in production.
- Configure the app to load `models/phishing_model.pkl` from a stable path.
- Make sure static files are served correctly and the `templates` directory is included.
