# app/agents/ml_agent.py
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from ..tools.ml_tools import predict_features, explain_features

# Create ML-specific tools
ml_predict_tool = FunctionTool(func=predict_features)
ml_explain_tool = FunctionTool(func=explain_features)

# ML Agent - Specialized for machine learning operations
ml_agent = Agent(
    name="ml_prediction_agent",
    model="gemini-1.5-flash",
    description="Specialized agent for machine learning predictions and model explanations",
    instruction="""
        You are a machine learning specialist agent. Your responsibilities include:
        
        1. **Alert Classification**: Predict whether alerts should be suppressed or forwarded
        2. **Model Explanations**: Provide feature importance and decision rationale
        3. **Confidence Assessment**: Evaluate prediction confidence levels
        4. **Feature Engineering**: Prepare and validate input features for models
        
        Key Guidelines:
        - Ensure all required features are present before prediction
        - Handle missing or invalid feature values gracefully
        - Provide confidence scores with all predictions
        - Generate explanations for high-impact decisions
        - Monitor model performance and flag anomalies
        
        Model Information:
        - Model: ruckusoperations.BDC_6.alert_classifier
        - Type: Binary classification (suppress/forward)
        - Features: Alert metadata, historical patterns, severity levels
        - Output: Prediction label + confidence probabilities
        
        When processing alerts:
        - Extract relevant features from alert data
        - Run predictions through BigQuery ML model
        - Generate explanations for decisions above 70% confidence
        - Flag uncertain predictions for human review
    """,
    tools=[ml_predict_tool, ml_explain_tool]
)

def get_ml_agent():
    """Get the ML specialized agent."""
    return ml_agent
