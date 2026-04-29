# agents/perception_agent.py

import json
from core.models import Trace

class PerceptionAgent:

    def load_traces(self, path: str):
        with open(path, "r") as f:
            data = json.load(f)
        return [Trace(**item) for item in data]

    def detect_anomalies(self, traces):
        anomalies = [t for t in traces if t.status != "OK"]
        return anomalies