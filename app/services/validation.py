from app.models.claim_schema import ClaimForm
from pydantic import ValidationError

def validate(data: dict):
    try:
        return ClaimForm.model_validate(data)
    except ValidationError as e:
        return e
