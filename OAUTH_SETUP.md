# OAuth 2.0 Setup Guide

This guide will help you set up OAuth 2.0 authentication for your X Agent.

## Why OAuth 2.0?

✅ **Benefits:**
- Better security (tokens instead of passwords)
- Automatic access token refresh
- User consent-based authentication
- Industry standard for API integration

## Step 1: Get OAuth 2.0 Credentials

1. Go to https://developer.twitter.com/en/portal/dashboard
2. Click your project/app
3. Go to **Settings** (gear icon)
4. Click **Edit** under "User authentication settings"
5. Enable **OAuth 2.0** and select **Web App**
6. Set your **Callback URI / Redirect URL** to: `http://127.0.0.1:3000/callback`
7. Under **Authentication Settings**, find:
   - **Client ID**
   - **Client Secret**
   
8. Copy these values and add to `.env`:
```
CLIENT_ID=your_client_id_here
CLIENT_SECRET=your_client_secret_here
CALLBACK_URL=http://127.0.0.1:3000/callback
```

## Step 2: Request Elevated Access

To post tweets, you need **Elevated** or **Pro** access:

1. Go to https://developer.twitter.com/en/portal/dashboard
2. Click **Products** → **X API**
3. Click **Get access** for **Elevated** tier (free)
4. Fill out the form:
   - **Use case**: "Building an AI agent to post tweets"
   - **Usage**: "Automated tweet posting"
   - Check "Yes" for bot disclosure if applicable
5. Click **Submit** and wait for approval (24-48 hours)

## Step 3: Authenticate Your Agent

Once you have OAuth 2.0 credentials:

```bash
# Start the OAuth server
python -m src.auth.oauth_server

# Or in PowerShell:
python src/auth/oauth_server.py
```

Then:
1. Open: http://127.0.0.1:3000 in your browser
2. Click "Login with Twitter"
3. Authorize the app
4. Your access token will be automatically saved!

## Step 4: Post Tweets

Your agent is now ready to post:

```bash
python main.py
```

Choose:
- **Option 1**: Post a direct tweet
- **Option 2**: AI-generate and post a tweet

## Troubleshooting

**Issue: "Limited access endpoints"**
- Solution: You need Elevated access. Submit the form at step 2 above.

**Issue: "OAuth callback not working"**
- Make sure your callback URL matches exactly: `http://127.0.0.1:3000/callback`
- Make sure the port 3000 is available

**Issue: "Connection refused"**
- The OAuth server isn't running. Start it first with:
  ```bash
  python src/auth/oauth_server.py
  ```

## API Endpoints

Once you start the OAuth server:

- `GET /` - Home page with setup instructions
- `GET /login` - Start OAuth flow
- `GET /callback` - OAuth callback (auto-handled)
- `GET /status` - Check authentication status
- `GET /revoke` - Revoke token and sign out

## Security Notes

⚠️ **Important:**
- Never share your `CLIENT_SECRET`
- Keep `.env` file private (add to `.gitignore`)
- Tokens should be stored securely
- For production, use proper token storage (database, vault, etc.)

## Next Steps

1. ✅ Get OAuth 2.0 credentials
2. ✅ Request Elevated access (wait for approval)
3. ✅ Run OAuth server and authenticate
4. ✅ Post tweets with your AI agent!

For more info: https://developer.twitter.com/en/docs/authentication/oauth-2-0
