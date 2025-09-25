# AI-Hackathon-BDC6

An intelligent alert processing system that uses Google's Agent Development Kit (ADK) to automatically classify, decide, and forward alerts using machine learning and rule-based decision making.

> 🎉 **Latest Update**: Web UI issues resolved! All ADK commands now working perfectly. [See Recent Improvements](#-recent-improvements)

## 🎯 Overview

This project implements an agentic AI system that:
- **Processes alerts** from BigQuery data sources
- **Predicts alert relevance** using BigQuery ML models
- **Makes intelligent decisions** based on ML predictions and business rules
- **Forwards actionable alerts** to Slack channels
- **Provides explanations** for decision-making transparency

## 🏗️ Architecture

### Multi-Agent Architecture
The system uses a **hierarchical multi-agent architecture** with specialized sub-agents coordinated by a root orchestrator:

```
                    ┌─────────────────────────────┐
                    │     User Query              │
                    └─────────────┬───────────────┘
                                  │
                    ┌─────────────▼───────────────┐
                    │   Root Orchestrator Agent   │
                    │     (Master Coordinator)    │
                    └─────────────┬───────────────┘
                                  │
        ┌─────────────────────────┼─────────────────────────┐
        │                         │                         │
        ▼                         ▼                         ▼
┌─────────────┐           ┌─────────────┐           ┌─────────────┐
│ BigQuery    │           │ ML Agent    │           │ Decision    │
│ Agent       │           │ (Predict &  │           │ Agent       │
│ (Data Ops)  │           │ Explain)    │           │ (Rules)     │
└─────────────┘           └─────────────┘           └─────────────┘
        │                         │                         │
        └─────────────────────────┼─────────────────────────┘
                                  │
                    ┌─────────────▼───────────────┐
                    │   Notification Agent        │
                    │   (Slack, Email, etc.)      │
                    └─────────────────────────────┘
```

### Agent Specialization
- **Root Orchestrator**: Coordinates workflow, delegates tasks, monitors performance
- **BigQuery Agent**: SQL operations, data extraction, status updates
- **ML Agent**: Predictions, explanations, feature engineering
- **Decision Agent**: Business rules, risk assessment, final decisions
- **Notification Agent**: Message formatting, multi-channel delivery
- **Data Agent**: ETL coordination, data quality assurance

## 📁 Project Structure

```
AI-Hackathon-BDC6/
├── alerts_agent/                # 🎯 ADK-compatible agent structure
│   ├── __init__.py              # ADK agent package
│   ├── agent.py                 # 🚀 ADK agent entry point (main)
│   ├── README.md                # ADK agent documentation
│   └── app/                     # 📦 Agent implementation (moved inside)
│       ├── __init__.py          # Package initialization
│       ├── agent_root.py        # 🤖 Root orchestrator agent
│       ├── run_local.py         # Local execution script
│       ├── test_sub_agents.py   # Sub-agent architecture test
│       ├── agents/              # 🔧 Specialized sub-agents
│       │   ├── __init__.py      # Agent registry
│       │   ├── bigquery_agent.py    # BigQuery data operations
│       │   ├── data_agent.py        # Data workflow coordination
│       │   ├── ml_agent.py          # ML predictions & explanations
│       │   ├── decision_agent.py    # Business logic & rules
│       │   └── notification_agent.py # Multi-channel notifications
│       └── tools/               # 🛠️ Function tools
│           ├── bq_tools.py      # BigQuery operations
│           ├── ml_tools.py      # ML prediction & explanation
│           ├── decision.py      # Business logic decisions
│           └── notify.py        # Slack notifications
├── setup_api_key.py             # 🔑 API key setup script
├── test_adk_commands.py         # 🧪 ADK command testing script
├── CONFIGURATION.md             # 📋 Configuration and troubleshooting guide
├── .gitignore                   # 🛡️ Git ignore rules
├── requirements.txt             # 📦 Python dependencies
└── README.md                   # 📖 This file
```

### 🏗️ **Architecture Notes**
- **`alerts_agent/`**: Main ADK agent directory (scanned by `adk web`)
- **`alerts_agent/app/`**: Implementation moved inside to avoid ADK conflicts
- **Dual Import System**: Works with both ADK loading and direct execution
- **Clean Separation**: Agent interface vs. implementation logic

## 🤖 Sub-Agent Architecture

### Root Orchestrator Agent
The **Root Orchestrator Agent** (`root_orchestrator_agent`) serves as the master coordinator:

- **Task Analysis**: Analyzes incoming requests to determine required sub-agents
- **Workflow Planning**: Designs optimal execution sequences for complex operations
- **Delegation Management**: Routes tasks to appropriate specialized agents
- **Quality Assurance**: Monitors performance and handles error recovery
- **Result Synthesis**: Combines outputs from multiple agents into coherent responses

### Specialized Sub-Agents

#### 1. **BigQuery Agent** (`bigquery_data_agent`)
- **Purpose**: Data operations specialist
- **Capabilities**: SQL query execution, data writing, ETL operations
- **Tools**: `run_sql`, `write_table`
- **Focus**: Optimized queries, data validation, batch processing

#### 2. **ML Agent** (`ml_prediction_agent`)
- **Purpose**: Machine learning specialist  
- **Capabilities**: Alert classification, model explanations, feature engineering
- **Tools**: `predict_features`, `explain_features`
- **Focus**: Model inference, confidence assessment, explainable AI

#### 3. **Decision Agent** (`decision_logic_agent`)
- **Purpose**: Business logic specialist
- **Capabilities**: Rule application, risk assessment, decision validation
- **Tools**: `decide`
- **Focus**: Policy enforcement, escalation logic, audit trails

#### 4. **Notification Agent** (`notification_delivery_agent`)
- **Purpose**: Communication specialist
- **Capabilities**: Message formatting, channel routing, delivery tracking
- **Tools**: `forward_to_slack`
- **Focus**: Multi-channel delivery, rate limiting, retry logic

#### 5. **Data Agent** (`data_coordination_agent`)
- **Purpose**: Data workflow coordinator
- **Capabilities**: Pipeline orchestration, data quality, batch processing
- **Tools**: `run_sql`, `write_table`
- **Focus**: ETL coordination, data lineage, quality assurance

### Agent Interaction Workflow

```
1. User Request → Root Orchestrator
2. Root Orchestrator → Task Analysis & Planning
3. Root Orchestrator → Delegate to BigQuery Agent (fetch alerts)
4. Root Orchestrator → Delegate to ML Agent (predictions)
5. Root Orchestrator → Delegate to Decision Agent (apply rules)
6. Root Orchestrator → Delegate to Notification Agent (send alerts)
7. Root Orchestrator → Delegate to BigQuery Agent (update status)
8. Root Orchestrator → Synthesize & Report Results
```

## 🛠️ Tools & Capabilities

### 1. **BigQuery Tools** (`bq_tools.py`)
- Execute SQL queries against BigQuery
- Fetch alert data with configurable row limits
- Write processed results back to tables

### 2. **ML Tools** (`ml_tools.py`)
- **Prediction**: Uses BigQuery ML model `ruckusoperations.BDC_6.alert_classifier`
- **Explanation**: Provides feature importance for transparency
- Supports structured feature input for model inference

### 3. **Decision Engine** (`decision.py`)
- **Rule-based logic**: Never suppress critical alerts
- **Confidence thresholds**: ML predictions with 80%+ confidence
- **Fallback strategy**: Default to forwarding when uncertain

### 4. **Notification System** (`notify.py`)
- Slack webhook integration
- Formatted alert messages with decision rationale
- Configurable via environment variables

## 🚀 Setup & Installation

### Prerequisites
- Python 3.9+
- Google Cloud Project with BigQuery access
- Google AI API access
- Slack webhook (optional)

### 1. Clone & Setup Environment
```bash
git clone <repository-url>
cd AI-Hackathon-BDC6

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Key

#### Quick Setup (Recommended)
```bash
# Run the setup script
python setup_api_key.py
```

#### Manual Setup
1. Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create a `.env` file:
```bash
# Use Google AI API (not Vertex AI)
GOOGLE_GENAI_USE_VERTEXAI=FALSE

# Google AI API Key (REQUIRED)
GOOGLE_API_KEY=AIza...your_actual_api_key_here

# Google Cloud Configuration (for BigQuery)
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json
GOOGLE_CLOUD_PROJECT=your-project-id

# Slack Integration (Optional)
SLACK_WEBHOOK=https://hooks.slack.com/services/...
```

> ⚠️ **Important**: The Google AI API key is required to run the agents. See [CONFIGURATION.md](CONFIGURATION.md) for troubleshooting.

### 3. BigQuery Setup
Ensure your BigQuery ML model is available:
```sql
-- Example model training (adjust for your data)
CREATE OR REPLACE MODEL `ruckusoperations.BDC_6.alert_classifier`
OPTIONS(
  model_type='LOGISTIC_REG',
  input_label_cols=['label']
) AS
SELECT
  feature1,
  feature2,
  feature3,
  label
FROM `your_dataset.training_data`;
```

## 🎮 Usage

### Run the Agent

#### Option 1: ADK Interactive CLI (Recommended)
```bash
# Activate virtual environment
source .venv/bin/activate

# Run interactive CLI with ADK
adk run alerts_agent

# With session saving
adk run alerts_agent --save_session --session_id my_session_001
```

#### Option 2: ADK Web UI
```bash
# Start web interface (run from project root)
adk web . --port 8080

# Access at: http://localhost:8080
```

#### Option 3: ADK API Server
```bash
# Start FastAPI server
adk api_server alerts_agent --port 8000

# API available at: http://localhost:8000/docs
```

#### Option 4: Custom Python Script
```bash
# Run with custom script (from alerts_agent directory)
cd alerts_agent
python -m app.run_local

# Or test the agent directly
python agent.py
```

### Example Interaction
```
User: "Process up to 100 pending alerts now and summarize."

Agent Response:
1. 🔍 Queries BigQuery for pending alerts
2. 🤖 Runs ML predictions on each alert  
3. ⚖️ Applies decision rules (critical alerts always forwarded)
4. 📢 Forwards actionable alerts to Slack
5. 📊 Provides summary of actions taken
```

### 🧪 Testing & Validation

#### Test Agent Loading
```bash
# Test direct agent loading
python alerts_agent/agent.py

# Test all ADK commands
python test_adk_commands.py

# Test sub-agent architecture
cd alerts_agent && python -m app.test_sub_agents
```

#### Verify Web UI
```bash
# Start web server
adk web . --port 8080

# Should show: "ADK Web Server started"
# Access: http://localhost:8080
# Should display: alerts_agent with 5 sub-agents
```

## 🔧 Configuration

### Agent Configuration (`agent_root.py`)
- **Model**: `gemini-1.5-flash` (Google AI)
- **Tools**: All 5 tools enabled by default
- **Instructions**: Customizable processing workflow

### ML Model Configuration (`ml_tools.py`)
- **Model Path**: `ruckusoperations.BDC_6.alert_classifier`
- **Prediction Features**: Configurable via function parameters
- **Explanation Depth**: Top-K feature importance (default: 5)

### Decision Rules (`decision.py`)
- **Critical Alerts**: Always forwarded (never suppressed)
- **Confidence Threshold**: 80% for ML-based suppression
- **Default Action**: Forward when uncertain

## 🚨 Troubleshooting

### Common Issues & Solutions

#### ❌ "No agents found in current folder"
**Problem**: ADK web UI shows this error  
**Solution**: Run `adk web . --port 8080` from project root (not `adk web alerts_agent`)  
**Details**: See [CONFIGURATION.md](CONFIGURATION.md#web-ui-issues)

#### ❌ "No module named 'app'"
**Problem**: Import errors when loading agent  
**Solution**: Directory structure was reorganized - agent now loads correctly  
**Verification**: Run `python alerts_agent/agent.py` to test

#### ❌ "Model not found" or API errors
**Problem**: Google AI API configuration issues  
**Solution**: 
1. Set `GOOGLE_GENAI_USE_VERTEXAI=FALSE` in `.env`
2. Configure `GOOGLE_API_KEY` with valid API key
3. Run `python setup_api_key.py` for guided setup  
**Details**: See [CONFIGURATION.md](CONFIGURATION.md)

#### ❌ BigQuery dataset errors
**Problem**: `Dataset ruckusoperations:alerts was not found`  
**Solution**: This is expected - create your BigQuery datasets as needed  
**Note**: Agent functions correctly; just needs data configuration

### 🔍 **Verification Steps**
1. ✅ **Agent Loads**: `python alerts_agent/agent.py` shows agent info
2. ✅ **Web UI Works**: `adk web . --port 8080` starts successfully  
3. ✅ **API Key Set**: No authentication errors in logs
4. ✅ **Sub-Agents**: All 5 sub-agents load without errors

## 📊 Key Features

### ✅ **Intelligent Processing**
- Automated alert classification using BigQuery ML
- Context-aware decision making with business rules
- Explainable AI with feature importance analysis

### ✅ **Scalable Architecture**
- Google ADK for robust agent orchestration
- Async processing for high throughput
- Modular tool design for easy extension

### ✅ **Production Ready**
- Comprehensive error handling
- Structured logging and monitoring
- Environment-based configuration

### ✅ **Integration Friendly**
- BigQuery native ML integration
- Slack webhook notifications
- RESTful API potential for web interfaces

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   # Run as module, not script
   python -m app.run_local  # ✅ Correct
   python app/run_local.py  # ❌ Wrong
   ```

2. **BigQuery Authentication**
   ```bash
   # Set service account credentials
   export GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json
   ```

3. **Model Not Found**
   - Verify BigQuery ML model exists and is accessible
   - Check project/dataset permissions

4. **API Quota Limits**
   - Monitor Google AI API usage
   - Implement rate limiting if needed

## 🎉 Recent Improvements

### ✅ **Resolved Issues (Latest Update)**

#### 🌐 **Web UI Fixed**
- **Issue**: "No agents found in current folder" error
- **Root Cause**: ADK was scanning multiple directories and failing on `app/` 
- **Solution**: Moved `app/` inside `alerts_agent/` to avoid ADK conflicts
- **Result**: Web UI now works perfectly at `http://localhost:8080`

#### 🔧 **Import System Redesigned**
- **Issue**: Module import conflicts between ADK and direct execution
- **Solution**: Implemented dual import system with fallback logic
- **Result**: Agent works in both `adk run` and `python agent.py` contexts

#### 🛡️ **Security Enhanced**
- **Added**: Comprehensive `.gitignore` file
- **Protected**: API keys, credentials, and sensitive data
- **Excluded**: Virtual environments, cache files, and build artifacts

#### 🏗️ **Architecture Optimized**
- **Restructured**: Clean separation between ADK interface and implementation
- **Improved**: Error handling and debugging information
- **Enhanced**: Documentation and troubleshooting guides

### 📈 **Current Status**
- ✅ **Fully Functional**: All ADK commands working (`run`, `web`, `api_server`)
- ✅ **Multi-Agent System**: 5 specialized sub-agents operational
- ✅ **Web UI**: Successfully loads and displays agent architecture
- ✅ **API Integration**: Google AI API properly configured
- ✅ **Production Ready**: Comprehensive error handling and logging

## 🔮 Future Enhancements

- [ ] **Web Interface**: Flask/FastAPI dashboard
- [ ] **Real-time Processing**: Pub/Sub integration
- [ ] **Advanced ML**: Custom model training pipeline
- [ ] **Multi-channel Notifications**: Email, Teams, PagerDuty
- [ ] **Analytics Dashboard**: Alert processing metrics
- [ ] **A/B Testing**: Decision rule optimization

## 📝 Development

### Adding New Tools
1. Create tool function in appropriate module
2. Add proper docstring for auto-schema generation
3. Register tool in `agent_root.py`
4. Test with sample data

### Testing

#### Test Sub-Agent Architecture
```bash
# Test the complete sub-agent architecture
python -m app.test_sub_agents

# This will test:
# - Agent registry and creation
# - Individual sub-agent functionality  
# - Root orchestrator delegation
# - Multi-agent workflow coordination
```

#### Test Root Orchestrator
```bash
# Run the main application
python -m app.run_local

# Test with complex multi-agent requests like:
# "Process 100 alerts using specialized sub-agents"
```

#### Test Individual Sub-Agents
```python
from app.agents import get_agent_by_type

# Test specific agents
bigquery_agent = get_agent_by_type('bigquery')
ml_agent = get_agent_by_type('ml')
decision_agent = get_agent_by_type('decision')
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is part of the AI Hackathon BDC6 initiative.

---

**Built with ❤️ using Google ADK, BigQuery ML, and Gemini AI**
