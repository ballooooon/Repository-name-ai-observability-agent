# services/audit_log_service.py

import json
from core.models import AuditLog

class AuditLogService:

    def load_logs(self, path):
        with open(path, "r") as f:
            data = json.load(f)
        return [AuditLog(**item) for item in data]