"""# api/index.py
# Vercel serverless function entry — imports and exposes the Flask app from src/app.py

from src.app import app

# Export both names commonly recognized by WSGI runtimes
application = app
