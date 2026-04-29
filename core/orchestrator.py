# core/orchestrator.py

from agents.perception_agent import PerceptionAgent
from agents.reasoning_agent import ReasoningAgent
from agents.execution_agent import ExecutionAgent
from services.audit_log_service import AuditLogService

class Orchestrator:

    def __init__(self):
        self.perception = PerceptionAgent()
        self.reasoning = ReasoningAgent()
        self.execution = ExecutionAgent()
        self.audit_service = AuditLogService()

    def run(self):
        traces = self.perception.load_traces("data/sample_traces.json")
        anomalies = self.perception.detect_anomalies(traces)

        logs = self.audit_service.load_logs("data/audit_logs.json")

        for anomaly in anomalies:
            diagnosis = self.reasoning.analyze(anomaly, logs)
            fix = self.execution.generate_fix(diagnosis)

            print("\n=== Diagnosis ===")
            print(diagnosis)
            print("\n=== Fix ===")
            print(fix)