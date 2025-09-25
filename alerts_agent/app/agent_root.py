# app/agent_root.py
from google.adk.agents import Agent

# Import sub-agents
from .agents import (
    get_bigquery_agent,
    get_ml_agent,
    get_decision_agent,
    get_notification_agent,
    get_data_agent
)

# ----------------------------
# Root Agent - Orchestrator of Sub-Agents
# ----------------------------

# Create sub-agent instances
bigquery_agent = get_bigquery_agent()
ml_agent = get_ml_agent()
decision_agent = get_decision_agent()
notification_agent = get_notification_agent()
data_agent = get_data_agent()

root_agent = Agent(
    name="root_orchestrator_agent",
    model="gemini-1.5-flash",  # Google AI API model
    description="Master orchestrator that coordinates specialized sub-agents for intelligent alert processing",
    instruction="""
        You are the Root Orchestrator Agent responsible for coordinating a team of specialized sub-agents 
        to process alerts intelligently. You have access to the following specialized sub-agents:

        🔹 **BigQuery Agent** (bigquery_data_agent): Handles all data operations (queries, writes, ETL)
        🔹 **ML Agent** (ml_prediction_agent): Performs predictions and generates explanations
        🔹 **Decision Agent** (decision_logic_agent): Applies business rules and makes final decisions
        🔹 **Notification Agent** (notification_delivery_agent): Delivers alerts through various channels
        🔹 **Data Agent** (data_coordination_agent): Coordinates data workflows and processing

        ## Your Orchestration Strategy:

        ### 1. **Task Analysis & Planning**
        - Analyze incoming requests to determine which sub-agents are needed
        - Plan the optimal workflow sequence for complex tasks
        - Coordinate parallel operations when possible

        ### 2. **Sub-Agent Coordination**
        - Transfer tasks to the BigQuery Agent for data operations
        - Route ML tasks to the ML Agent for predictions and explanations
        - Send decision-making tasks to the Decision Agent for business logic
        - Handle notifications through the Notification Agent
        - Coordinate data workflows through the Data Agent

        ### 3. **Standard Alert Processing Workflow**
        For alert processing requests, coordinate the following sequence:
        1. **Data Extraction**: Transfer to BigQuery Agent to fetch pending alerts
        2. **ML Processing**: Transfer to ML Agent for alert classification and explanations
        3. **Decision Making**: Transfer to Decision Agent to apply business rules
        4. **Notification Delivery**: Transfer to Notification Agent for actionable alerts
        5. **Status Updates**: Transfer back to BigQuery Agent to update alert status

        ### 4. **Quality Assurance**
        - Monitor sub-agent performance and coordinate error handling
        - Ensure data consistency across all operations
        - Provide comprehensive summaries of multi-agent operations
        - Handle escalations and retry logic

        ### 5. **Communication Guidelines**
        - Provide clear, structured summaries of orchestrated operations
        - Report on sub-agent performance and any issues encountered
        - Maintain transparency in decision-making processes
        - Offer insights on workflow optimization opportunities

        ## Key Principles:
        - **Delegation**: Transfer tasks to the most appropriate specialized sub-agent
        - **Coordination**: Sequence operations across multiple agents efficiently
        - **Monitoring**: Track progress and handle errors across the agent network
        - **Synthesis**: Combine results from multiple agents into coherent responses
        - **Optimization**: Continuously improve workflow efficiency and reliability

        ## Available Sub-Agents:
        - Use agent transfers to delegate specific tasks to specialized agents
        - Each sub-agent has its own tools and expertise area
        - Coordinate the sequence of operations for complex multi-step workflows
        - Monitor and synthesize results from multiple agent interactions

        When processing requests, analyze the task requirements and transfer control to the 
        appropriate sub-agents in the optimal sequence for efficient and reliable execution.
    """,
    sub_agents=[
        bigquery_agent,
        ml_agent,
        decision_agent,
        notification_agent,
        data_agent
    ]
)

def get_agent():
    """Get the root orchestrator agent."""
    return root_agent

def get_sub_agents():
    """Get all available sub-agents."""
    return {
        'bigquery': bigquery_agent,
        'ml': ml_agent,
        'decision': decision_agent,
        'notification': notification_agent,
        'data': data_agent
    }

def get_agent_architecture():
    """Get the complete agent architecture information."""
    return {
        'root_agent': {
            'name': 'root_orchestrator_agent',
            'role': 'Master orchestrator and coordinator',
            'has_tools': False,  # Root agent has no tools, only sub-agents
            'has_sub_agents': True,
            'sub_agent_count': len(root_agent.sub_agents),
            'capabilities': [
                'Task analysis and planning',
                'Sub-agent coordination via transfers',
                'Workflow orchestration',
                'Quality assurance and monitoring',
                'Result synthesis and reporting'
            ]
        },
        'sub_agents': {
            'bigquery': {
                'name': 'bigquery_data_agent',
                'role': 'Data operations specialist',
                'tools': ['run_sql', 'write_table'],
                'capabilities': ['SQL queries', 'Data writing', 'ETL operations']
            },
            'ml': {
                'name': 'ml_prediction_agent',
                'role': 'Machine learning specialist',
                'tools': ['predict_features', 'explain_features'],
                'capabilities': ['Alert classification', 'Model explanations', 'Feature engineering']
            },
            'decision': {
                'name': 'decision_logic_agent',
                'role': 'Business logic specialist',
                'tools': ['decide'],
                'capabilities': ['Rule application', 'Risk assessment', 'Decision validation']
            },
            'notification': {
                'name': 'notification_delivery_agent',
                'role': 'Communication specialist',
                'tools': ['forward_to_slack'],
                'capabilities': ['Message formatting', 'Channel routing', 'Delivery tracking']
            },
            'data': {
                'name': 'data_coordination_agent',
                'role': 'Data workflow coordinator',
                'tools': ['run_sql', 'write_table'],
                'capabilities': ['Pipeline orchestration', 'Data quality', 'Batch processing']
            }
        },
        'architecture_type': 'hierarchical_multi_agent',
        'coordination_method': 'agent_transfers',
        'workflow': {
            'standard_alert_processing': [
                'Root Agent: Analyze request and plan workflow',
                'Transfer to BigQuery Agent: Fetch alerts',
                'Transfer to ML Agent: Generate predictions',
                'Transfer to Decision Agent: Apply business rules',
                'Transfer to Notification Agent: Deliver notifications',
                'Transfer to BigQuery Agent: Update status',
                'Root Agent: Synthesize and report results'
            ]
        }
    }
