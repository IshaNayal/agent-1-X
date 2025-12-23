# X (Twitter) Posting Agent

A Python agent that automatically posts content to X (Twitter) with optional AI-powered tweet generation.

## Features

✨ **Two Posting Modes:**
1. **Direct Posting** - Post content directly with validation
2. **AI-Powered Generation** - Automatically generate engaging tweets from prompts using OpenAI

🤖 **Smart Features:**
- Automatic tweet length validation (280 character limit)
- Dry-run mode to test without posting
- Error handling and logging
- Character counter
- Support for LangChain for advanced prompt handling

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get API Credentials

#### Twitter/X API:
1. Go to [Twitter Developer Portal](https://developer.twitter.com/en/portal/dashboard)
2. Create an app or use existing one
3. Generate/copy your credentials:
   - API Key (Consumer Key)
   - API Secret (Consumer Secret)
   - Access Token
   - Access Token Secret

#### OpenAI API (Optional - for AI tweet generation):
1. Go to [OpenAI Platform](https://platform.openai.com/account/api-keys)
2. Create a new API key
3. Copy your API key

### 3. Configure Environment Variables

1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` and add your credentials:
```
X_API_KEY=your_api_key
X_API_SECRET=your_api_secret
X_ACCESS_TOKEN=your_access_token
X_ACCESS_SECRET=your_access_secret
OPENAI_API_KEY=your_openai_key  # Optional
```

## Usage

### Running the Agent

```bash
python main.py
```

### Option 1: Direct Tweet Posting
```
Select option (1-3): 1
📋 Enter tweet content (max 280 chars): Hello world! This is my first tweet.
```

### Option 2: AI-Powered Tweet Generation
```
Select option (1-3): 2
📝 Describe what you want to post about: I just launched an amazing new project
🤖 Generating tweet with AI...
🤖 Generated Tweet:
Just dropped something special 🚀 Check out my new project - it's going to change everything. Excited to share more soon! #NewProject #Launch
```

## Project Structure

```
agent-1-X/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── .env.example           # Environment variables template
├── src/
│   ├── agents/
│   │   └── x_agent.py     # Main agent logic
│   ├── auth/
│   │   └── x_auth.py      # Twitter API authentication
│   ├── tools/
│   │   └── x_post_tool.py # Tweet posting and generation
│   ├── config/
│   │   └── settings.py    # Configuration loading
│   └── core/
│       └── runner.py      # Agent runner
└── tests/                 # Test files
```

## API Reference

### `run_x_agent(prompt, dry_run=True, use_ai=False)`

Run the X posting agent.

**Parameters:**
- `prompt` (str): The tweet content or AI prompt
- `dry_run` (bool): If True, simulates posting without actual API call (default: True)
- `use_ai` (bool): If True, generates tweet content using AI (default: False)

**Returns:** Dictionary with status and results

**Example:**
```python
from src.core.runner import run_x_agent

# Direct posting
result = run_x_agent("Hello world!", dry_run=False)

# AI-powered generation
result = run_x_agent("My new project launch", dry_run=False, use_ai=True)
```

## Security Notes

⚠️ **Important:**
- Never commit `.env` file to version control
- Keep your API keys confidential
- Use separate API keys for development and production
- Regularly rotate your credentials
- The `.env.example` file shows the required format

## Error Handling

The agent includes robust error handling:
- Invalid tweet length validation
- Empty content checks
- API connection error handling
- AI generation fallback to original prompt if API fails

## Dry-Run Mode

By default, the agent runs in dry-run mode, which:
- ✅ Shows the tweet that would be posted
- ✅ Validates content
- ❌ Does NOT actually post to Twitter

To enable actual posting, change `dry_run=False` in the code.

## Rate Limiting

Twitter/X API has rate limits. The agent includes basic validation but be mindful of:
- API rate limits per endpoint
- Account-level posting limits
- Use appropriate delays between multiple posts

## Troubleshooting

**Issue: "OPENAI_API_KEY not set"**
- Solution: Add OPENAI_API_KEY to `.env` file or it will use the prompt as-is

**Issue: "Tweet exceeds 280 characters"**
- Solution: Shorten your content or let AI generation create a shorter version

**Issue: Authentication errors**
- Solution: Verify all credentials in `.env` are correct and have proper permissions

## License

MIT

## Support

For issues or questions, refer to:
- [Twitter API Docs](https://developer.twitter.com/en/docs)
- [LangChain Docs](https://python.langchain.com/)
- [Tweepy Docs](https://docs.tweepy.org/)
