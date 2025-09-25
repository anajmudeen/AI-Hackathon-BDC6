# alerts_agent/agent.py - ADK Agent Entry Point
"""
Main agent entry point for the AI-Hackathon-BDC6 alert processing system.
This file is used by the `adk run` command to start the interactive CLI.
"""

import sys
import os

# Add the parent directory to the Python path so we can import from app
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Also add the current working directory to handle different execution contexts
current_dir = os.getcwd()
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

try:
    # Try relative import first (for ADK)
    from .app.agent_root import get_agent, get_agent_architecture
except ImportError:
    try:
        # Try absolute import (for direct execution)
        from alerts_agent.app.agent_root import get_agent, get_agent_architecture
    except ImportError as e:
        print(f"Import error: {e}")
        print(f"Current working directory: {os.getcwd()}")
        print(f"Python path: {sys.path[:3]}...")  # Show first 3 entries
        print(f"Parent directory: {parent_dir}")
        raise

# Export the main agent for ADK to discover
agent = get_agent()

# Alternative export methods that ADK might look for
def get_main_agent():
    """Get the main agent for ADK."""
    return get_agent()

# For backward compatibility
root_agent = agent

# Application metadata
APP_NAME = "alerts_app"
APP_DESCRIPTION = "AI-Hackathon-BDC6: Intelligent Alert Processing System"

if __name__ == "__main__":
    # This allows the agent to be run directly as well
    print("🤖 AI-Hackathon-BDC6 Alert Processing Agent")
    print("=" * 50)
    print(f"Agent Name: {agent.name}")
    print(f"Description: {agent.description}")
    print(f"Sub-Agents: {len(agent.sub_agents)}")
    
    # Display architecture info
    arch = get_agent_architecture()
    print(f"\nArchitecture: {arch['architecture_type']}")
    print(f"Coordination: {arch['coordination_method']}")
    print(f"Root Agent Tools: {arch['root_agent']['has_tools']}")
    print(f"Root Agent Sub-Agents: {arch['root_agent']['has_sub_agents']}")
    
    print("\n🔧 Sub-Agents:")
    for agent_type, details in arch['sub_agents'].items():
        print(f"  • {details['name']}: {', '.join(details['tools'])}")
    
    print("\nTo run interactively, use: adk run alerts_agent")
    print("To run with custom script, use: python -m app.run_local")
