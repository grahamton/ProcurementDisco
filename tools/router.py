import json
import os
from datetime import datetime, timezone


class ToolRouter:
    def __init__(self, audit_log_path):
        self.audit_log_path = audit_log_path

    def _audit(self, record):
        record["timestamp"] = datetime.now(timezone.utc).isoformat()
        os.makedirs(os.path.dirname(self.audit_log_path), exist_ok=True)
        with open(self.audit_log_path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record) + "\n")

    def call(self, tool_name, args, intent_id):
        if tool_name == "get_order_status":
            result = {
                "order_id": args.get("order_id"),
                "status": "PROCESSING",
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "fulfillment": {"status": "PENDING"}
            }
        elif tool_name == "get_invoice_status":
            result = {
                "invoice_id": args.get("invoice_id"),
                "status": "ISSUED",
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "amount_due": 0.0,
                "currency": "USD"
            }
        elif tool_name == "get_tracking":
            result = {
                "carrier": args.get("carrier"),
                "tracking_number": args.get("tracking_number"),
                "status": "IN_TRANSIT",
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        else:
            raise ValueError("Unsupported tool")

        self._audit({
            "intent_id": intent_id,
            "tool": tool_name,
            "args": args,
            "confirmation": False
        })
        return result
