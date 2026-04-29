# agents/reasoning_agent.py

from core.models import DiagnosisResult

class ReasoningAgent:

    def analyze(self, anomaly, audit_logs):
        """
        模拟 CoT 推理
        """

        # Step 1: 检查是否是网络问题
        if anomaly.status == "TIMEOUT":
            return DiagnosisResult(
                root_cause="Network timeout suspected",
                confidence=0.6,
                suggestion="Check network latency"
            )

        # Step 2: 交叉审计日志
        for log in audit_logs:
            if log.action == "KEY_ROTATED":
                return DiagnosisResult(
                    root_cause="Service account key rotated",
                    confidence=0.95,
                    suggestion="Refresh credentials"
                )

        return DiagnosisResult(
            root_cause="Unknown",
            confidence=0.3,
            suggestion="Manual inspection required"
        )