import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # Twitter API v1.1 credentials (deprecated)
    X_API_KEY = os.getenv("X_API_KEY")
    X_API_SECRET = os.getenv("X_API_SECRET")
    X_ACCESS_TOKEN = os.getenv("X_ACCESS_TOKEN")
    X_ACCESS_SECRET = os.getenv("X_ACCESS_SECRET")
    
    # Twitter API v2 OAuth 2.0 credentials (recommended)
    CLIENT_ID = os.getenv("CLIENT_ID")
    CLIENT_SECRET = os.getenv("CLIENT_SECRET")
    BEARER_TOKEN = os.getenv("BEARER_TOKEN")
    ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
    
    # OAuth callback
    CALLBACK_URL = os.getenv("CALLBACK_URL", "http://127.0.0.1:3000/callback")

settings = Settings()
