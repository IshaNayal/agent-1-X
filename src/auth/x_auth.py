import tweepy
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Load directly from environment
BEARER_TOKEN = os.getenv("BEARER_TOKEN")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
X_API_KEY = os.getenv("X_API_KEY")
X_API_SECRET = os.getenv("X_API_SECRET")
X_ACCESS_TOKEN = os.getenv("X_ACCESS_TOKEN")
X_ACCESS_SECRET = os.getenv("X_ACCESS_SECRET")

def get_x_client_v2():
    """
    Create and return a tweepy Client for Twitter API v2 using Bearer Token.
    This is the recommended approach for modern Twitter API.
    """
    if not BEARER_TOKEN:
        print("⚠️  BEARER_TOKEN not set. Cannot initialize v2 client.")
        return None
    
    return tweepy.Client(bearer_token=BEARER_TOKEN)

def get_x_client_oauth2():
    """
    Create and return a tweepy Client using OAuth 2.0 with Access Token.
    Use this after going through OAuth 2.0 flow.
    """
    if not ACCESS_TOKEN:
        print("⚠️  ACCESS_TOKEN not set. Please authenticate first.")
        return None
    
    return tweepy.Client(token=ACCESS_TOKEN)

def get_x_client_v1():
    """
    Create and return a tweepy API client for Twitter API v1.1.
    Uses OAuth1 for authentication (legacy).
    """
    if not all([X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET]):
        print("⚠️  v1.1 credentials not set.")
        return None
    
    auth = tweepy.OAuth1UserHandler(
        X_API_KEY,
        X_API_SECRET,
        X_ACCESS_TOKEN,
        X_ACCESS_SECRET
    )
    return tweepy.API(auth, wait_on_rate_limit=True)

def get_x_client():
    """
    Get the best available Twitter client.
    Priority: v1.1 OAuth (most reliable) > OAuth 2.0 Access Token > Bearer Token (v2)
    """
    # Try v1.1 first (most reliable with proper credentials)
    v1_client = get_x_client_v1()
    if v1_client:
        return v1_client
    
    # Try OAuth 2.0 
    if ACCESS_TOKEN:
        return get_x_client_oauth2()
    
    # Try Bearer Token (v2 API)
    if BEARER_TOKEN:
        return get_x_client_v2()
    
    return None
