#!/usr/bin/env python3
"""
Setup script to help configure the Google AI API key for AI-Hackathon-BDC6
"""

import os
import sys
from pathlib import Path

def main():
    """Setup Google AI API key for the project."""
    print("🔧 AI-Hackathon-BDC6: API Key Setup")
    print("=" * 50)
    
    # Check current configuration
    env_file = Path(".env")
    current_key = os.getenv("GOOGLE_API_KEY")
    
    print(f"📁 Environment file: {env_file.absolute()}")
    print(f"🔑 Current API key: {'SET' if current_key else 'NOT SET'}")
    
    if current_key:
        print(f"   Key preview: {current_key[:10]}...{current_key[-4:] if len(current_key) > 14 else ''}")
    
    print("\n📋 Steps to get your Google AI API key:")
    print("1. Go to: https://aistudio.google.com/app/apikey")
    print("2. Click 'Create API Key'")
    print("3. Copy the generated key (starts with 'AIza')")
    
    # Get API key from user
    print("\n" + "=" * 50)
    api_key = input("🔑 Enter your Google AI API key (or press Enter to skip): ").strip()
    
    if not api_key:
        print("⚠️  Skipping API key setup.")
        print("   You can set it later in .env file or as environment variable:")
        print("   export GOOGLE_API_KEY=your_api_key_here")
        return
    
    if not api_key.startswith("AIza"):
        print("⚠️  Warning: API key should start with 'AIza'")
        confirm = input("   Continue anyway? (y/N): ").strip().lower()
        if confirm != 'y':
            print("❌ Setup cancelled.")
            return
    
    # Update .env file
    try:
        # Read existing .env content
        env_content = []
        if env_file.exists():
            with open(env_file, 'r') as f:
                env_content = f.readlines()
        
        # Update or add API key
        api_key_set = False
        for i, line in enumerate(env_content):
            if line.strip().startswith('GOOGLE_API_KEY=') or line.strip().startswith('#GOOGLE_API_KEY='):
                env_content[i] = f"GOOGLE_API_KEY={api_key}\n"
                api_key_set = True
                break
        
        if not api_key_set:
            env_content.append(f"GOOGLE_API_KEY={api_key}\n")
        
        # Write updated content
        with open(env_file, 'w') as f:
            f.writelines(env_content)
        
        print(f"✅ API key saved to {env_file}")
        
        # Verify configuration
        print("\n🧪 Testing configuration...")
        
        # Set environment variable for this session
        os.environ["GOOGLE_API_KEY"] = api_key
        
        try:
            # Test agent loading
            sys.path.insert(0, str(Path.cwd()))
            from alerts_agent.agent import agent
            
            print(f"✅ Agent loaded successfully: {agent.name}")
            print(f"   Model: {agent.model}")
            print(f"   Sub-agents: {len(agent.sub_agents)}")
            
        except Exception as e:
            print(f"⚠️  Agent loading test failed: {e}")
            print("   This might be normal if dependencies aren't fully configured.")
        
        print("\n🚀 Ready to run!")
        print("   adk run alerts_agent")
        
    except Exception as e:
        print(f"❌ Error updating .env file: {e}")
        print("   Please manually add to .env file:")
        print(f"   GOOGLE_API_KEY={api_key}")

if __name__ == "__main__":
    main()
