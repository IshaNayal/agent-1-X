from src.agents.x_agent import XAgent

def run_x_agent(prompt: str, dry_run: bool = True, use_ai: bool = False):
    """
    Run the X posting agent.
    
    Args:
        prompt: The tweet content or AI prompt
        dry_run: If True, simulates posting without actual API call
        use_ai: If True, generates tweet content using AI
        
    Returns:
        Dictionary with operation status and results
    """
    agent = XAgent()
    return agent.run(prompt, dry_run=dry_run, use_ai=use_ai)
