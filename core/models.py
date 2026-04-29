from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Trace:
    trace_id: str
    service: str
    status: str
    timestamp: str

@dataclass
class AuditLog:
    service_account: str
    action: str
    timestamp: str

@dataclass
class DiagnosisResult:
    root_cause: str
    confidence: float
    suggestion: str