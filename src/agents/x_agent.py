from src.tools.x_post_tool import post_to_x, generate_tweet

class XAgent:
    def __init__(self):
        self.name = "X Posting Agent"

    def run(self, content: str, dry_run: bool = True, use_ai: bool = False):
        if not content.strip():
            raise ValueError("Tweet content is empty")

        # If AI generation is enabled, generate tweet from prompt
        if use_ai:
            content = generate_tweet(content)
            print(f"\n🤖 Generated Tweet:\n{content}")
        
        # Validate tweet length
        if len(content) > 280:
            raise ValueError(f"Tweet exceeds 280 characters (current: {len(content)})")

        return post_to_x(content, dry_run=dry_run)
