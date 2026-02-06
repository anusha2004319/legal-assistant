"""
Audit logging module for legal assistant
Maintains confidential audit trails of all contract analyses
"""
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional
import hashlib
import uuid

from config import AUDIT_LOGS_DIR, ENABLE_AUDIT_LOGGING, GDPR_COMPLIANT


class AuditLogger:
    """Handles audit logging for contract analyses"""

    def __init__(self):
        self.audit_dir = AUDIT_LOGS_DIR
        self.audit_dir.mkdir(parents=True, exist_ok=True)
        
        # Setup file logging
        self.logger = logging.getLogger("legal_assistant_audit")
        self.logger.setLevel(logging.INFO)
        
        # File handler
        handler = logging.FileHandler(self.audit_dir / "audit.log")
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def log_contract_analysis(
        self,
        contract_name: str,
        contract_type: str,
        analysis_result: Dict[str, Any],
        user_ip: Optional[str] = None,
        anonymize: bool = True
    ) -> str:
        """
        Log contract analysis with audit trail
        
        Args:
            contract_name: Name of the contract
            contract_type: Type of contract
            analysis_result: Results of analysis
            user_ip: IP address of user (for optional tracking)
            anonymize: Whether to anonymize sensitive data
            
        Returns:
            Audit ID for reference
        """
        if not ENABLE_AUDIT_LOGGING:
            return ""

        audit_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()

        audit_record = {
            "audit_id": audit_id,
            "timestamp": timestamp,
            "contract_name": self._anonymize_name(contract_name) if anonymize else contract_name,
            "contract_type": contract_type,
            "user_ip": self._hash_ip(user_ip) if (user_ip and GDPR_COMPLIANT) else None,
            "risk_score": analysis_result.get("risk_score"),
            "risk_level": analysis_result.get("risk_level"),
            "clauses_extracted": len(analysis_result.get("clauses", [])),
            "export_format": analysis_result.get("export_format"),
        }

        # Log to file
        audit_file = self.audit_dir / f"audit_{datetime.now().strftime('%Y_%m_%d')}.json"
        self._append_to_json_file(audit_file, audit_record)
        
        # Also log via Python logger
        self.logger.info(
            f"Contract analyzed: {audit_id} | Type: {contract_type} | Risk: "
            f"{analysis_result.get('risk_level')}"
        )

        return audit_id

    def log_export(
        self,
        audit_id: str,
        export_format: str,
        export_size_kb: float,
        timestamp: Optional[str] = None
    ) -> None:
        """Log export operation"""
        if not ENABLE_AUDIT_LOGGING:
            return

        export_record = {
            "audit_id": audit_id,
            "action": "export",
            "export_format": export_format,
            "export_size_kb": export_size_kb,
            "timestamp": timestamp or datetime.now().isoformat()
        }

        export_file = self.audit_dir / f"exports_{datetime.now().strftime('%Y_%m_%d')}.json"
        self._append_to_json_file(export_file, export_record)
        self.logger.info(f"Export logged: {audit_id} | Format: {export_format}")

    def log_error(
        self,
        error_message: str,
        contract_name: str = None,
        traceback_str: str = None
    ) -> None:
        """Log errors for debugging"""
        if not ENABLE_AUDIT_LOGGING:
            return

        error_record = {
            "timestamp": datetime.now().isoformat(),
            "error_message": error_message,
            "contract_name": contract_name,
            "traceback": traceback_str
        }

        error_file = self.audit_dir / f"errors_{datetime.now().strftime('%Y_%m_%d')}.json"
        self._append_to_json_file(error_file, error_record)
        self.logger.error(f"Error: {error_message}")

    @staticmethod
    def _anonymize_name(name: str) -> str:
        """Anonymize contract name for GDPR compliance"""
        hash_obj = hashlib.sha256(name.encode())
        return f"contract_{hash_obj.hexdigest()[:8]}"

    @staticmethod
    def _hash_ip(ip_address: str) -> str:
        """Hash IP address for GDPR compliance"""
        if not ip_address:
            return None
        hash_obj = hashlib.sha256(ip_address.encode())
        return hash_obj.hexdigest()[:16]

    @staticmethod
    def _append_to_json_file(file_path: Path, record: Dict) -> None:
        """Append record to JSON file"""
        records = []
        if file_path.exists():
            try:
                with open(file_path, 'r') as f:
                    records = json.load(f)
                    if not isinstance(records, list):
                        records = [records]
            except json.JSONDecodeError:
                records = []

        records.append(record)

        with open(file_path, 'w') as f:
            json.dump(records, f, indent=2)

    def get_audit_summary(self, days: int = 7) -> Dict[str, Any]:
        """Get summary of recent audits"""
        target_date = datetime.now().strftime('%Y_%m_%d')
        audit_file = self.audit_dir / f"audit_{target_date}.json"
        
        if not audit_file.exists():
            return {"total_analyses": 0, "risk_distribution": {}}

        try:
            with open(audit_file, 'r') as f:
                records = json.load(f)
                if not isinstance(records, list):
                    records = [records]

            risk_dist = {}
            for record in records:
                risk_level = record.get("risk_level", "UNKNOWN")
                risk_dist[risk_level] = risk_dist.get(risk_level, 0) + 1

            return {
                "total_analyses": len(records),
                "risk_distribution": risk_dist,
                "average_risk_score": sum(r.get("risk_score", 0) for r in records) / len(records) if records else 0
            }
        except Exception as e:
            self.logger.error(f"Error reading audit summary: {e}")
            return {"error": str(e)}


# Global audit logger instance
audit_logger = AuditLogger()
