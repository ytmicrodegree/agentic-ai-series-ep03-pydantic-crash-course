import json
from typing import Literal
from pydantic import BaseModel, Field

class RefundDecision(BaseModel):
    order_id: str
    action: Literal["approve", "reject", "escalate"]
    amount: float = Field(ge=0, le=5000)
    reason: str

tool = {
    "name": "issue_refund",
    "description": "Decide and record a refund for an order",
    "input_schema": RefundDecision.model_json_schema(),
}
print(json.dumps(tool, indent=2))
