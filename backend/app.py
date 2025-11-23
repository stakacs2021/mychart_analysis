"""
MyChart Data Export Tool - Backend Server
Main Flask application entry point
"""

from flask import Flask
from flask_cors import CORS
from flask_session import Session
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configure CORS (Cross-Origin Resource Sharing)
# Update allowed origins for production
CORS(app, origins=os.getenv('FRONTEND_URL', 'http://localhost:3000'))

# Configure session
app.config['SECRET_KEY'] = os.getenv('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_PERMANENT'] = False
Session(app)

# Epic API Configuration
EPIC_CONFIG = {
    'client_id': os.getenv('EPIC_CLIENT_ID'),
    'client_secret': os.getenv('EPIC_CLIENT_SECRET'),
    'auth_url': os.getenv('EPIC_AUTH_URL'),
    'token_url': os.getenv('EPIC_TOKEN_URL'),
    'fhir_base_url': os.getenv('EPIC_FHIR_BASE_URL'),
    'redirect_uri': os.getenv('EPIC_REDIRECT_URI', 'http://localhost:5001/auth/callback')
}

@app.route('/')
def health_check():
    """Health check endpoint"""
    return {
        'status': 'ok',
        'message': 'MyChart Data Export Tool API is running',
        'version': '0.1.0'
    }

@app.route('/api/config')
def get_config():
    """Return public configuration (no secrets)"""
    return {
        'auth_url': EPIC_CONFIG['auth_url'],
        'redirect_uri': EPIC_CONFIG['redirect_uri'],
        'fhir_base_url': EPIC_CONFIG['fhir_base_url']
    }

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))  # Default to 5001 to avoid macOS AirPlay conflict
    debug = os.getenv('NODE_ENV', 'development') == 'development'
    print(f"Starting server on http://localhost:{port}")
    print(f"Health check: http://localhost:{port}/")
    app.run(host='0.0.0.0', port=port, debug=debug)

