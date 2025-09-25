# Configuration Guide for AI-Hackathon-BDC6

## 🔧 Google AI API vs Vertex AI Configuration

### Issue Resolution

If you encounter this error when running `adk run alerts_agent`:
```
Publisher Model `projects/ruckusoperations/locations/us-central1/publishers/google/models/gemini-1.5-flash` was not found
```

This means the system is trying to use **Vertex AI** instead of the **Google AI API**.

### Solution

#### 1. Get Your Google AI API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the generated API key

#### 2. Update Environment Configuration

Edit your `.env` file to use Google AI API:

```bash
# Use Google AI API instead of Vertex AI
GOOGLE_GENAI_USE_VERTEXAI=FALSE

# Google AI API Key (REQUIRED - replace with your actual key)
GOOGLE_API_KEY=AIza...your_actual_api_key_here

# Google Cloud settings (for BigQuery and other services)
GOOGLE_CLOUD_PROJECT=ruckusoperations
GOOGLE_CLOUD_LOCATION=us-central1
```

#### 3. Alternative: Set Environment Variable

Instead of using `.env`, you can set the API key directly:

```bash
export GOOGLE_API_KEY=AIza...your_actual_api_key_here
adk run alerts_agent
```

#### 4. Model Configuration

The agents are configured to use the standard model name:
```python
model="gemini-1.5-flash"  # Works with Google AI API when GOOGLE_GENAI_USE_VERTEXAI=FALSE
```

The key is setting `GOOGLE_GENAI_USE_VERTEXAI=FALSE` in your environment to ensure the Google AI API is used instead of Vertex AI.

## 🌐 Web UI Issues

### Problem: "No agents found in current folder"

If you see this error when running `adk web`:
```
Failed to load agents. To get started, run
adk web
in the folder that contains the agents.
Warning: No agents found in current folder.
```

### Solution

The `adk web` command expects a directory structure where each subdirectory contains an agent. Use the correct command:

```bash
# ❌ Wrong - this looks for agents in alerts_agent/ subdirectory
adk web alerts_agent --port 8080

# ✅ Correct - this looks for agent subdirectories in current directory
adk web . --port 8080
```

The command should be run from the project root directory (`AI-Hackathon-BDC6/`) and will automatically find the `alerts_agent/` subdirectory.

### Verification

Test your configuration:

```bash
# Test agent loading
python alerts_agent/agent.py

# Test ADK run (requires API key)
adk run alerts_agent
```

## 🚀 Running the Application

### Method 1: ADK Interactive CLI (Recommended)
```bash
source .venv/bin/activate
adk run alerts_agent
```

### Method 2: ADK Web UI
```bash
source .venv/bin/activate
adk web alerts_agent --port 8080
# Open: http://localhost:8080
```

### Method 3: ADK API Server
```bash
source .venv/bin/activate
adk api_server alerts_agent --port 8000
# API docs: http://localhost:8000/docs
```

### Method 4: Custom Python Script
```bash
source .venv/bin/activate
python -m app.run_local
```

## 🔍 Troubleshooting

### Common Issues

#### 1. API Key Not Set
**Error**: Authentication errors or API key missing
**Solution**: Set `GOOGLE_API_KEY` in `.env` or environment

#### 2. Vertex AI vs Google AI Confusion
**Error**: Model not found in Vertex AI
**Solution**: Set `GOOGLE_GENAI_USE_VERTEXAI=FALSE` in `.env`

#### 3. BigQuery Authentication
**Error**: BigQuery access denied
**Solution**: Set up Google Cloud credentials for BigQuery access

#### 4. Import Errors
**Error**: Module not found errors
**Solution**: Run from project root and ensure virtual environment is activated

### Environment Variables Reference

| Variable | Purpose | Example |
|----------|---------|---------|
| `GOOGLE_API_KEY` | Google AI API authentication | `AIza...` |
| `GOOGLE_GENAI_USE_VERTEXAI` | Force Google AI API usage | `FALSE` |
| `GOOGLE_CLOUD_PROJECT` | GCP project for BigQuery | `your-project-id` |
| `GOOGLE_CLOUD_LOCATION` | GCP region | `us-central1` |
| `SLACK_WEBHOOK` | Slack notifications | `https://hooks.slack.com/...` |

### Logging

ADK automatically sets up logging. Check logs at:
```bash
tail -F /var/folders/.../agents_log/agent.latest.log
```

## 📚 Additional Resources

- [Google AI Studio](https://aistudio.google.com/) - Get API keys
- [Google ADK Documentation](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-builder/adk-overview)
- [BigQuery Setup](https://cloud.google.com/bigquery/docs/quickstarts)
- [Slack Webhooks](https://api.slack.com/messaging/webhooks)
