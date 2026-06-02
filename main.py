#!/usr/bin/env python3
"""
Instagram AI Poster - Main orchestration script
Generates AI content and publishes to Instagram daily
"""

import sys
import json
from datetime import datetime
from ai import generate_post
from instagram import publish_post

def run_daily_post():
    """
    Execute the daily Instagram post workflow
    """
    print("\n" + "="*60)
    print("🤖 Instagram AI Poster - Daily Run")
    print(f"⏰ Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60 + "\n")
    
    try:
        # Step 1: Generate content with AI
        print("1️⃣  Generating post content with AI...")
        content = generate_post()
        print("✅ Content generated!\n")
        print("📝 Generated content:")
        print("-" * 60)
        print(content)
        print("-" * 60 + "\n")
        
        # Step 2: Publish to Instagram
        print("2️⃣  Publishing to Instagram...")
        result = publish_post(content)
        
        if "error" in result:
            print(f"\n❌ Failed to publish: {result['error']}")
            return False
        
        print(f"\n✅ Post published successfully!")
        print(f"📊 Post ID: {result.get('id')}")
        
        # Step 3: Log success
        log_post(content, result)
        
        print("\n" + "="*60)
        print("✨ Daily post completed successfully!")
        print("="*60 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error during execution: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def log_post(content, result):
    """
    Log published post to file for records
    """
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "content": content,
        "instagram_response": result
    }
    
    try:
        with open("posts_log.json", "a") as f:
            json.dump(log_entry, f, ensure_ascii=False, indent=2)
            f.write("\n---\n")
        print("📝 Post logged to posts_log.json")
    except Exception as e:
        print(f"⚠️  Could not log post: {str(e)}")

if __name__ == "__main__":
    success = run_daily_post()
    sys.exit(0 if success else 1)
