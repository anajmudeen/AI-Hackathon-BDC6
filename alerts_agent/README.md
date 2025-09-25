# AI-Hackathon-BDC6 Alert Processing Agent

This directory contains the ADK-compatible agent structure for the AI-Hackathon-BDC6 alert processing system.

## Quick Start

### Run with ADK CLI
```bash
# Interactive CLI mode
adk run alerts_agent

# With session saving
adk run alerts_agent --save_session

# With specific session ID
adk run alerts_agent --save_session --session_id my_session_001
```

### Run with Web UI
```bash
# Start web interface
adk web alerts_agent
```

### Run as API Server
```bash
# Start FastAPI server
adk api_server alerts_agent
```

## Agent Architecture

- **Root Agent**: `root_orchestrator_agent` (no tools, coordinates sub-agents)
- **Sub-Agents**: 5 specialized agents with their own tools
- **Coordination**: Agent transfers for task delegation
- **Architecture**: Hierarchical multi-agent system

### Sub-Agents:
1. **BigQuery Agent**: Data operations (run_sql, write_table)
2. **ML Agent**: Predictions and explanations (predict_features, explain_features)
3. **Decision Agent**: Business logic (decide)
4. **Notification Agent**: Communications (forward_to_slack)
5. **Data Agent**: Workflow coordination (run_sql, write_table)

## Example Interactions

### Basic Alert Processing
```
User: Process 50 pending alerts and summarize the results.

Agent: I'll coordinate the sub-agents to process your alerts:
1. Transfer to BigQuery Agent to fetch 50 pending alerts
2. Transfer to ML Agent for predictions and explanations
3. Transfer to Decision Agent to apply business rules
4. Transfer to Notification Agent for actionable alerts
5. Transfer back to BigQuery Agent to update status
6. Provide comprehensive summary
```

### Architecture Information
```
User: Show me your agent architecture.

Agent: I'm a hierarchical multi-agent system with:
- Root orchestrator (no tools, coordinates workflow)
- 5 specialized sub-agents with dedicated tools
- Agent transfer coordination method
- Modular, scalable design
```

## Configuration

The agent automatically loads configuration from the parent `app/` directory:
- Agent definitions: `app/agents/`
- Tools: `app/tools/`
- Root orchestrator: `app/agent_root.py`

## Logging

ADK automatically sets up logging. Check logs at:
```bash
tail -F /var/folders/.../agents_log/agent.latest.log
```
