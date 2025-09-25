# app/test_sub_agents.py
"""
Test script to demonstrate the sub-agent architecture
"""

import asyncio
from google.genai.types import Content, Part
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from .agent_root import get_agent, get_sub_agents, get_agent_architecture
from .agents import get_agent_by_type, list_agent_types

async def test_root_orchestrator():
    """Test the root orchestrator agent with sub-agent delegation."""
    print("🚀 Testing Root Orchestrator Agent with Sub-Agent Architecture")
    print("=" * 70)
    
    # Get the root orchestrator agent
    root_agent = get_agent()
    
    # Setup session and runner
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name="alerts_app", user_id="testuser")
    runner = Runner(agent=root_agent, session_service=session_service, app_name="alerts_app")
    
    # Test orchestration with a complex alert processing request
    prompt_text = """
    I need you to process alerts using your specialized sub-agents. Please:
    
    1. Plan a workflow to process 50 pending alerts
    2. Transfer to the BigQuery agent to fetch alert data
    3. Transfer to the ML agent for predictions and explanations
    4. Transfer to the Decision agent to apply business rules
    5. Transfer to the Notification agent to handle notifications
    
    Show me how you would orchestrate this multi-agent workflow using agent transfers.
    """
    
    message = Content(parts=[Part.from_text(text=prompt_text)], role="user")
    
    print("📝 User Request:")
    print(prompt_text)
    print("\n🤖 Root Orchestrator Response:")
    print("-" * 50)
    
    try:
        async for ev in runner.run_async(user_id="testuser", session_id=session.id, new_message=message):
            if ev.content and ev.content.parts:
                response_text = ev.content.parts[0].text
                if response_text:
                    print(response_text)
    except Exception as e:
        print(f"❌ Error during orchestration: {str(e)}")

def test_agent_architecture():
    """Test and display the agent architecture."""
    print("\n🏗️ Agent Architecture Overview")
    print("=" * 70)
    
    # Display available agent types
    agent_types = list_agent_types()
    print(f"📋 Available Sub-Agent Types: {', '.join(agent_types)}")
    
    # Get architecture details
    architecture = get_agent_architecture()
    
    print(f"\n👑 Root Agent: {architecture['root_agent']['name']}")
    print(f"   Role: {architecture['root_agent']['role']}")
    print(f"   Architecture: {architecture['architecture_type']}")
    print(f"   Coordination: {architecture['coordination_method']}")
    print(f"   Has Tools: {architecture['root_agent']['has_tools']}")
    print(f"   Has Sub-Agents: {architecture['root_agent']['has_sub_agents']}")
    print(f"   Sub-Agent Count: {architecture['root_agent']['sub_agent_count']}")
    print("   Capabilities:")
    for capability in architecture['root_agent']['capabilities']:
        print(f"   • {capability}")
    
    print(f"\n🔧 Sub-Agents ({len(architecture['sub_agents'])} total):")
    for agent_type, details in architecture['sub_agents'].items():
        print(f"\n   🔹 {details['name']} ({agent_type})")
        print(f"      Role: {details['role']}")
        print(f"      Tools: {', '.join(details['tools'])}")
        print(f"      Capabilities: {', '.join(details['capabilities'])}")
    
    print(f"\n⚡ Standard Workflow:")
    for i, step in enumerate(architecture['workflow']['standard_alert_processing'], 1):
        print(f"   {i}. {step}")

def test_individual_sub_agents():
    """Test individual sub-agent creation."""
    print("\n🧪 Testing Individual Sub-Agent Creation")
    print("=" * 70)
    
    agent_types = list_agent_types()
    
    for agent_type in agent_types:
        try:
            agent = get_agent_by_type(agent_type)
            print(f"✅ {agent_type.capitalize()} Agent: {agent.name}")
            print(f"   Description: {agent.description}")
            print(f"   Tools: {len(agent.tools)} available")
        except Exception as e:
            print(f"❌ Failed to create {agent_type} agent: {str(e)}")
        print()

async def main():
    """Main test function."""
    print("🎯 AI-Hackathon-BDC6: Sub-Agent Architecture Test")
    print("=" * 70)
    
    # Test 1: Display architecture
    test_agent_architecture()
    
    # Test 2: Test individual sub-agents
    test_individual_sub_agents()
    
    # Test 3: Test root orchestrator (requires API keys)
    try:
        await test_root_orchestrator()
    except Exception as e:
        print(f"\n⚠️ Root orchestrator test skipped (likely missing API keys): {str(e)}")
        print("   This is expected if Google AI API credentials are not configured.")
    
    print("\n✨ Sub-Agent Architecture Test Complete!")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(main())
