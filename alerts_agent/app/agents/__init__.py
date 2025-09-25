# app/agents/__init__.py
"""
Agent Registry - Central management for all specialized agents
"""

from .bigquery_agent import get_bigquery_agent
from .data_agent import get_data_agent
from .ml_agent import get_ml_agent
from .decision_agent import get_decision_agent
from .notification_agent import get_notification_agent

# Agent Registry - Maps agent types to their instances
AGENT_REGISTRY = {
    'bigquery': get_bigquery_agent,
    'data': get_data_agent,
    'ml': get_ml_agent,
    'decision': get_decision_agent,
    'notification': get_notification_agent,
}

def get_agent_by_type(agent_type: str):
    """
    Get a specialized agent by type.
    
    Args:
        agent_type: Type of agent ('bigquery', 'data', 'ml', 'decision', 'notification')
        
    Returns:
        Agent instance for the specified type
        
    Raises:
        ValueError: If agent_type is not recognized
    """
    if agent_type not in AGENT_REGISTRY:
        available_types = ', '.join(AGENT_REGISTRY.keys())
        raise ValueError(f"Unknown agent type '{agent_type}'. Available types: {available_types}")
    
    return AGENT_REGISTRY[agent_type]()

def get_all_agents():
    """
    Get all available specialized agents.
    
    Returns:
        Dictionary mapping agent types to agent instances
    """
    return {agent_type: get_func() for agent_type, get_func in AGENT_REGISTRY.items()}

def list_agent_types():
    """
    List all available agent types.
    
    Returns:
        List of available agent type strings
    """
    return list(AGENT_REGISTRY.keys())

# Export commonly used agents
__all__ = [
    'get_bigquery_agent',
    'get_data_agent', 
    'get_ml_agent',
    'get_decision_agent',
    'get_notification_agent',
    'get_agent_by_type',
    'get_all_agents',
    'list_agent_types',
    'AGENT_REGISTRY'
]
