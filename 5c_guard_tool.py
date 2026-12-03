from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class RefundDecision(BaseModel):
    order_id: str
    action: Literal["approve", "reject", "escalate"]
    amount: float = Field(ge=0, le=5000)
    reason: str

def issue_refund(decision: RefundDecision):
    print(f"Refunding Rs.{decision.amount} for order {decision.order_id}")

# Arguments the LLM produced for the tool call
llm_args = {"order_id": "A1", "action": "approve", "amount": 99999, "reason": "angry customer"}

try:
    issue_refund(RefundDecision(**llm_args))
except ValidationError as e:
    print("Blocked before the real action ran:")
    print(e)
