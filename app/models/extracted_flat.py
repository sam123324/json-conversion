from pydantic import BaseModel
from typing import Optional

class FlatClaimExtraction(BaseModel):
    policy_number: Optional[str] = None
    certificate_number: Optional[str] = None

    insured_name: Optional[str] = None
    insured_address: Optional[str] = None
    insured_city: Optional[str] = None
    insured_state: Optional[str] = None
    insured_pincode: Optional[str] = None
    insured_phone_number: Optional[str] = None
    insured_email_id: Optional[str] = None

    patient_name: Optional[str] = None
    patient_relationship: Optional[str] = None
    patient_date_of_birth: Optional[str] = None
    patient_gender: Optional[str] = None

    hospital_name: Optional[str] = None
    diagnosis: Optional[str] = None
    date_of_admission: Optional[str] = None
    date_of_discharge: Optional[str] = None

    pre_hospitalization_expenses: Optional[int] = None
    hospitalization_expenses: Optional[int] = None
    post_hospitalization_expenses: Optional[int] = None
    health_checkup_cost: Optional[int] = None
