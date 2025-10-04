import os
from langsmith import Client

def initialize_langsmith():
    """Initialize LangSmith client."""
    api_key = os.getenv("LANGCHAIN_API_KEY")
    if not api_key:
        print("Warning: LANGCHAIN_API_KEY not found in environment variables.")
        return None
    
    return Client(api_key=api_key)

def log_feedback_to_langsmith(client, run_id, feedback_key, score, comment=None):
    """Log feedback to LangSmith."""
    if not client:
        print("Warning: LangSmith client not initialized.")
        return
    
    try:
        client.create_feedback(
            run_id=run_id,
            key=feedback_key,
            score=score,
            comment=comment
        )
        print(f"Feedback logged successfully for run {run_id}")
    except Exception as e:
        print(f"Error logging feedback: {str(e)}")

def get_langsmith_runs(client, project_name, limit=10):
    """Get recent runs from LangSmith."""
    if not client:
        print("Warning: LangSmith client not initialized.")
        return []
    
    try:
        runs = client.list_runs(
            project_name=project_name,
            limit=limit
        )
        return runs
    except Exception as e:
        print(f"Error getting runs: {str(e)}")
        return []