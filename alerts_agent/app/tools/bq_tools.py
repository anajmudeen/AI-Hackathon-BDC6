# app/tools/bq_tools.py
from google.cloud import bigquery
client = bigquery.Client()

def run_sql(sql: str, max_rows: int):
    """Execute SQL query in BigQuery and return results as JSON.
    
    Args:
        sql: SQL query string
        max_rows: Maximum rows to fetch
        
    Returns:
        Query results as dictionary with status and rows
    """
    job = client.query(sql)
    rows = [dict(r) for r in job.result(max_results=max_rows)]
    return {"status": "ok", "rows": rows}

def write_table(table: str, rows: list[dict]):
    """Write rows to a BigQuery table.
    
    Args:
        table: Fully qualified table name (e.g., 'project.dataset.table')
        rows: List of dictionaries representing rows to insert
        
    Returns:
        Write operation result with status and count or errors
    """
    errors = client.insert_rows_json(table, rows)
    if errors:
        return {"status": "error", "errors": errors}
    return {"status": "ok", "inserted": len(rows)}
