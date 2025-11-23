"""
Epic API Configuration
Centralized configuration for Epic FHIR API
"""

import os
from dotenv import load_dotenv

load_dotenv()

class EpicConfig:
    """Epic API configuration class"""
    
    CLIENT_ID = os.getenv('EPIC_CLIENT_ID')
    CLIENT_SECRET = os.getenv('EPIC_CLIENT_SECRET')
    AUTH_URL = os.getenv('EPIC_AUTH_URL')
    TOKEN_URL = os.getenv('EPIC_TOKEN_URL')
    FHIR_BASE_URL = os.getenv('EPIC_FHIR_BASE_URL')
    REDIRECT_URI = os.getenv('EPIC_REDIRECT_URI', 'http://localhost:5001/auth/callback')
    
    # OAuth2 Scopes (may need adjustment based on Epic requirements)
    SCOPES = [
        'patient/*.read',
        'user/*.read'
    ]
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present"""
        required = [
            cls.CLIENT_ID,
            cls.CLIENT_SECRET,
            cls.AUTH_URL,
            cls.TOKEN_URL,
            cls.FHIR_BASE_URL
        ]
        
        missing = [name for name, value in zip(
            ['EPIC_CLIENT_ID', 'EPIC_CLIENT_SECRET', 'EPIC_AUTH_URL', 
             'EPIC_TOKEN_URL', 'EPIC_FHIR_BASE_URL'], required) if not value]
        
        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")
        
        return True

