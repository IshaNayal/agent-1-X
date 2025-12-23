"""
Twitter OAuth 2.0 Authentication Server
This handles the OAuth 2.0 flow to get access tokens for posting tweets.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from flask import Flask, request, redirect, jsonify
import tweepy
from dotenv import load_dotenv

load_dotenv()

# Load settings from environment
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
CALLBACK_URL = os.getenv("CALLBACK_URL", "http://127.0.0.1:3000/callback")

app = Flask(__name__)

# OAuth state for security
STATE = "x_agent_state_123"

def get_oauth_client():
    """Initialize OAuth 2.0 client"""
    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError("CLIENT_ID and CLIENT_SECRET must be set in .env")
    
    return tweepy.OAuth2UserHandler(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=CALLBACK_URL,
        scopes=["tweet.read", "tweet.write", "users.read"]
    )

@app.route('/login')
def login():
    """
    Redirect user to Twitter OAuth login page
    Visit: http://127.0.0.1:3000/login
    """
    try:
        oauth_client = get_oauth_client()
        auth_url = oauth_client.get_authorization_url(state=STATE)
        return redirect(auth_url)
    except Exception as e:
        return f"Error: {str(e)}", 500

@app.route('/callback')
def callback():
    """
    Handle OAuth callback from Twitter
    Twitter redirects here after user authorizes
    """
    try:
        code = request.args.get('code')
        state = request.args.get('state')
        
        # Verify state matches
        if state != STATE:
            return "State parameter mismatch", 403
        
        # Get access token
        oauth_client = get_oauth_client()
        oauth_client.request_access_token(code)
        
        # Save token to .env (in production, use secure storage)
        access_token = oauth_client.access_token
        
        # Update .env file
        env_path = os.path.join(os.path.dirname(__file__), '..', '..', '.env')
        with open(env_path, 'r') as f:
            lines = f.readlines()
        
        # Update or add ACCESS_TOKEN
        token_found = False
        for i, line in enumerate(lines):
            if line.startswith('ACCESS_TOKEN='):
                lines[i] = f'ACCESS_TOKEN={access_token}\n'
                token_found = True
                break
        
        if not token_found:
            lines.append(f'ACCESS_TOKEN={access_token}\n')
        
        with open(env_path, 'w') as f:
            f.writelines(lines)
        
        return jsonify({
            "status": "success",
            "message": "✅ Authentication successful! Your access token has been saved.",
            "token": access_token
        })
    
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"❌ Authentication failed: {str(e)}"
        }), 500

@app.route('/status')
def status():
    """Check authentication status"""
    try:
        access_token = os.getenv("ACCESS_TOKEN")
        if access_token:
            return jsonify({
                "status": "authenticated",
                "message": "✅ You are authenticated and ready to post tweets!"
            })
        else:
            return jsonify({
                "status": "not_authenticated",
                "message": "❌ Not authenticated. Visit /login to authenticate."
            })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })

@app.route('/revoke')
def revoke():
    """Revoke access token"""
    try:
        oauth_client = get_oauth_client()
        oauth_client.revoke_token()
        
        # Remove token from .env
        env_path = os.path.join(os.path.dirname(__file__), '..', '..', '.env')
        with open(env_path, 'r') as f:
            lines = f.readlines()
        
        lines = [line for line in lines if not line.startswith('ACCESS_TOKEN=')]
        lines.append('ACCESS_TOKEN=\n')
        
        with open(env_path, 'w') as f:
            f.writelines(lines)
        
        return jsonify({
            "status": "revoked",
            "message": "✅ Token revoked successfully"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/')
def index():
    """Home page with instructions"""
    return """
    <html>
    <head>
        <title>X AI Agent - OAuth Setup</title>
        <style>
            body { font-family: Arial; margin: 40px; }
            .button { 
                display: inline-block;
                padding: 10px 20px;
                margin: 10px;
                background-color: #1DA1F2;
                color: white;
                text-decoration: none;
                border-radius: 20px;
            }
            .info { background-color: #f0f0f0; padding: 20px; border-radius: 5px; }
            footer { margin-top: 40px; font-size: 12px; color: #666; }
        </style>
    </head>
    <body>
        <h1>🐦 X AI Agent - OAuth 2.0 Setup</h1>
        
        <div class="info">
            <h2>Instructions:</h2>
            <ol>
                <li>Click "Login with Twitter" below</li>
                <li>Authorize the app in Twitter</li>
                <li>Your access token will be saved automatically</li>
                <li>You can now post tweets with the agent!</li>
            </ol>
        </div>
        
        <a href="/login" class="button">🔐 Login with Twitter</a>
        <a href="/status" class="button">📊 Check Status</a>
        <a href="/revoke" class="button">🔓 Revoke Access</a>
        
        <footer>
            <a href="/terms">Terms of Service</a> | 
            <a href="/privacy">Privacy Policy</a>
        </footer>
    </body>
    </html>
    """

@app.route('/terms')
def terms():
    """Terms of Service"""
    return """
    <html>
    <head>
        <title>Terms of Service - X AI Agent</title>
        <style>
            body { font-family: Arial; margin: 40px; max-width: 800px; }
            a { color: #1DA1F2; }
        </style>
    </head>
    <body>
        <h1>Terms of Service</h1>
        <p><strong>Last Updated:</strong> December 2025</p>
        
        <h2>1. Acceptance of Terms</h2>
        <p>By using this X AI Agent application, you agree to comply with these terms and conditions.</p>
        
        <h2>2. Use License</h2>
        <p>This application is provided for personal and research purposes. You agree not to misuse or abuse this service.</p>
        
        <h2>3. Twitter API Usage</h2>
        <p>This application uses Twitter API. Your use must comply with Twitter's Terms of Service.</p>
        
        <h2>4. Limitation of Liability</h2>
        <p>This application is provided "as is" without warranties. We are not liable for any damages arising from your use.</p>
        
        <h2>5. Changes to Terms</h2>
        <p>We may update these terms at any time. Continued use constitutes acceptance of updated terms.</p>
        
        <p><a href="/">← Back to Home</a></p>
    </body>
    </html>
    """

@app.route('/privacy')
def privacy():
    """Privacy Policy"""
    return """
    <html>
    <head>
        <title>Privacy Policy - X AI Agent</title>
        <style>
            body { font-family: Arial; margin: 40px; max-width: 800px; }
            a { color: #1DA1F2; }
        </style>
    </head>
    <body>
        <h1>Privacy Policy</h1>
        <p><strong>Last Updated:</strong> December 2025</p>
        
        <h2>1. Information We Collect</h2>
        <p>We collect information necessary to authenticate with Twitter API, including OAuth tokens and user credentials.</p>
        
        <h2>2. How We Use Your Data</h2>
        <p>Your data is used solely to authenticate and authorize tweet posting on your behalf. We do not share, sell, or distribute your information.</p>
        
        <h2>3. Data Storage</h2>
        <p>OAuth tokens are stored locally in your .env file. We do not maintain servers storing your credentials.</p>
        
        <h2>4. Third-Party Services</h2>
        <p>This application integrates with Twitter API. Twitter's privacy policy applies to data handled by Twitter.</p>
        
        <h2>5. Your Rights</h2>
        <p>You can revoke access at any time by visiting the /revoke endpoint or revoking access through your Twitter settings.</p>
        
        <h2>6. Changes to Privacy Policy</h2>
        <p>We may update this policy. Your continued use constitutes acceptance of changes.</p>
        
        <p><a href="/">← Back to Home</a></p>
    </body>
    </html>
    """

if __name__ == '__main__':
    import io
    import sys
    # Fix encoding for emojis on Windows
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("Starting X Agent OAuth Server")
    print("Visit: http://127.0.0.1:3000")
    print("Login: http://127.0.0.1:3000/login")
    app.run(host='127.0.0.1', port=3000, debug=True)
