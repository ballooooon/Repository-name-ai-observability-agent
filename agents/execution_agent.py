# agents/execution_agent.py

class ExecutionAgent:

    def generate_fix(self, diagnosis):
        if "key rotated" in diagnosis.root_cause.lower():
            return """
gcloud iam service-accounts keys create new-key.json \
--iam-account=your-service-account
"""
        elif "network" in diagnosis.root_cause.lower():
            return "Restart network / check VPC rules"
        else:
            return "No automatic fix available"