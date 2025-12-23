from src.auth.x_auth import get_x_client
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
import os

def generate_tweet(prompt: str) -> str:
    """
    Generate a tweet using LangChain and OpenAI.
    Requires OPENAI_API_KEY environment variable.
    """
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("⚠️  OPENAI_API_KEY not set. Using prompt as-is.")
            return prompt[:280]
        
        llm = OpenAI(api_key=api_key, temperature=0.7, max_tokens=60)
        
        template = """Create a short, engaging X (Twitter) post based on this idea.
        The post must be under 280 characters, engaging, and conversational.
        
        Idea: {idea}
        
        Post:"""
        
        prompt_template = PromptTemplate(input_variables=["idea"], template=template)
        chain = prompt_template | llm
        
        generated = chain.invoke({"idea": prompt})
        
        # Extract just the text content
        if hasattr(generated, 'text'):
            tweet_text = generated.text.strip()
        else:
            tweet_text = str(generated).strip()
        
        # Ensure it's within 280 chars
        if len(tweet_text) > 280:
            tweet_text = tweet_text[:277] + "..."
        
        return tweet_text
        
    except Exception as e:
        print(f"⚠️  AI generation failed: {e}. Using original prompt.")
        return prompt[:280]

def post_to_x(text: str, dry_run: bool = True):
    """
    Post a tweet to X (Twitter) using available API version.
    Supports both v2 API and v1.1 API.
    
    Args:
        text: Tweet content (max 280 characters)
        dry_run: If True, only simulates posting without actual request
        
    Returns:
        Dictionary with status and response data
    """

    if dry_run:
        print("\n🟡 DRY RUN MODE - Tweet NOT posted")
        print(f"\n📄 Tweet Content:\n\"{text}\"")
        print(f"\n📊 Character Count: {len(text)}/280")
        return {
            "status": "dry_run", 
            "content": text,
            "char_count": len(text)
        }

    try:
        client = get_x_client()
        
        if not client:
            return {
                "status": "error",
                "error": "No authentication credentials available. Please add credentials to .env"
            }
        
        # Try v2 API (modern)
        if hasattr(client, 'create_tweet'):
            try:
                response = client.create_tweet(text=text)
                tweet_id = response.data['id'] if isinstance(response.data, dict) else response.data.id
                print("\n✅ Tweet Posted Successfully (v2 API)!")
                print(f"🔗 Tweet URL: https://twitter.com/i/web/status/{tweet_id}")
                return {
                    "status": "posted",
                    "tweet_id": tweet_id,
                    "content": text,
                    "url": f"https://twitter.com/i/web/status/{tweet_id}",
                    "api_version": "v2"
                }
            except Exception as e:
                pass  # Try v1.1
        
        # Fallback to v1.1 API
        if hasattr(client, 'update_status'):
            try:
                response = client.update_status(status=text)
                print("\n✅ Tweet Posted Successfully (v1.1 API)!")
                print(f"🔗 Tweet URL: https://twitter.com/{response.user.screen_name}/status/{response.id}")
                return {
                    "status": "posted",
                    "tweet_id": response.id,
                    "content": text,
                    "url": f"https://twitter.com/{response.user.screen_name}/status/{response.id}",
                    "api_version": "v1.1"
                }
            except Exception as e:
                error_msg = str(e)
                if "453" in error_msg or "Limited" in error_msg:
                    return {
                        "status": "error",
                        "error": "Limited API access. You need ELEVATED access to post tweets.",
                        "solution": "Visit https://developer.twitter.com/en/portal/dashboard > Products > X API > Request Elevated Access"
                    }
                raise
        
        return {
            "status": "error",
            "error": "Client does not support posting"
        }
        
    except Exception as e:
        error_msg = str(e)
        print(f"\n❌ Error posting tweet: {error_msg}")
        
        # Provide helpful error messages
        if "Limited" in error_msg or "access" in error_msg.lower() or "453" in error_msg:
            print("\n" + "="*60)
            print("⚠️  LIMITED API ACCESS DETECTED")
            print("="*60)
            print("\nYour app has LIMITED v1.1 endpoints access.")
            print("To post tweets, you need to request ELEVATED access:\n")
            print("1. Go to: https://developer.twitter.com/en/portal/dashboard")
            print("2. Click: Products → X API")
            print("3. Click: Get access → Elevated (free)")
            print("4. Fill form and submit")
            print("5. Wait for approval (24-48 hours)")
            print("\nOnce approved, you'll be able to post tweets!")
            print("="*60 + "\n")
        
        return {
            "status": "error",
            "error": error_msg
        }
