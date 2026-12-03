from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class RefundDecision(BaseModel):
    order_id: str
    action: Literal["approve", "reject", "escalate"]
    amount: float = Field(ge=0, le=5000)
    reason: str

# Simulated LLM answers: the first is bad, the second is good
llm_answers = [
    '{"order_id": "A1", "action": "refund_now", "amount": "-50", "reason": "late delivery"}',
    '{"order_id": "A1", "action": "approve", "amount": 500, "reason": "late delivery"}',
]

for attempt, raw in enumerate(llm_answers, start=1):
    try:
        decision = RefundDecision.model_validate_json(raw)
        print(f"Attempt {attempt}: OK ->", decision)
        break
    except ValidationError as e:
        print(f"Attempt {attempt}: FAILED")
        print(e)
        print("-> sending this error back to the LLM and asking it to fix it\n")
