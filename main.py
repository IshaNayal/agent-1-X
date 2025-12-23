#!/usr/bin/env python3
"""
X AI Agent - Terminal CLI
Post tweets directly from the command line
"""

from src.core.runner import run_x_agent
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(
        description='X AI Agent - Post tweets from terminal',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "Hello world!"
  python main.py "Check this out" --ai
  python main.py "My tweet" --real
  python main.py --interactive
        """
    )
    
    parser.add_argument('content', nargs='?', help='Tweet content to post')
    parser.add_argument('--ai', action='store_true', help='Use AI to generate tweet from prompt')
    parser.add_argument('--real', action='store_true', help='Actually post (default: dry-run mode)')
    parser.add_argument('--interactive', '-i', action='store_true', help='Interactive mode')
    
    args = parser.parse_args()
    
    # Interactive mode
    if args.interactive or not args.content:
        print("\n=== X Posting Agent ===\n")
        print("📝 Options:")
        print("1. Post a tweet")
        print("2. Auto-generate and post (AI-powered)")
        print("3. Exit\n")
        
        choice = input("Select option (1-3): ").strip()
        
        if choice == "1":
            content = input("\n📋 Enter tweet content (max 280 chars): ").strip()
            if not content:
                print("❌ Tweet content cannot be empty")
                return
            
            use_ai = False
            dry_run = not args.real
            
        elif choice == "2":
            content = input("\n📝 Describe what you want to post about: ").strip()
            if not content:
                print("❌ Prompt cannot be empty")
                return
            
            use_ai = True
            dry_run = not args.real
            
        elif choice == "3":
            print("\n👋 Goodbye!")
            return
        else:
            print("❌ Invalid option")
            return
    else:
        content = args.content
        use_ai = args.ai
        dry_run = not args.real
    
    # Show mode
    mode = "REAL" if not dry_run else "DRY RUN"
    ai_text = " (AI-powered)" if use_ai else ""
    print(f"\n⚙️  Mode: {mode}{ai_text}")
    
    if not dry_run:
        confirm = input("⚠️  This will POST to your Twitter account. Continue? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("❌ Posting cancelled")
            return
    
    # Run agent
    if use_ai:
        print("\n🤖 Generating tweet with AI...")
    
    result = run_x_agent(content, dry_run=dry_run, use_ai=use_ai)
    
    # Display result
    print("\n✅ Result:")
    if result['status'] == 'posted':
        print(f"   Tweet ID: {result.get('tweet_id')}")
        if 'url' in result:
            print(f"   URL: {result['url']}")
    elif result['status'] == 'dry_run':
        print(f"   Content: {result['content']}")
        print(f"   Length: {result['char_count']}/280")
    elif result['status'] == 'error':
        print(f"   Error: {result['error']}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏸️  Cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

