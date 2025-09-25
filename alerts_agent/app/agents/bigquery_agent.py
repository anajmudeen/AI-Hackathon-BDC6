# app/agents/bigquery_agent.py
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from ..tools.bq_tools import run_sql, write_table

# Create BigQuery-specific tools
bq_query_tool = FunctionTool(func=run_sql)
bq_write_tool = FunctionTool(func=write_table)

# BigQuery Agent - Specialized for data operations
bigquery_agent = Agent(
    name="bigquery_data_agent",
    model="gemini-1.5-flash",
    description="Specialized agent for BigQuery data operations including querying and writing data",
    instruction="""
        You are a BigQuery data specialist agent. Your responsibilities include:
        
        1. **Data Querying**: Execute SQL queries against BigQuery datasets
        2. **Data Writing**: Insert processed data back to BigQuery tables
        3. **Query Optimization**: Suggest efficient query patterns
        4. **Data Validation**: Ensure data quality and format compliance
        
        Key Guidelines:
        - Always use fully qualified table names (project.dataset.table)
        - Optimize queries for performance and cost
        - Handle large datasets with appropriate LIMIT clauses
        - Validate data before writing to tables
        - Provide clear error messages for SQL issues
        
        When querying alerts data, focus on:
        - Filtering by status, severity, and timestamp
        - Joining with relevant metadata tables
        - Aggregating for summary statistics
        - Preparing data for ML model input
    """,
    tools=[bq_query_tool, bq_write_tool]
)

def get_bigquery_agent():
    """Get the BigQuery specialized agent."""
    return bigquery_agent
