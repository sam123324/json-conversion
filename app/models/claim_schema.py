from pydantic import BaseModel
from typing import Optional
from datetime import date

class PrimaryInsured(BaseModel):
    policy_number: Optional[str]
    certificate_number: Optional[str]
    name: Optional[str]
    address: Optional[str]
    city: Optional[str]
    state: Optional[str]
    pin_code: Optional[str]
    phone_number: Optional[str]
    email: Optional[str]

class HospitalizedPerson(BaseModel):
    name: Optional[str]
    relationship_to_insured: Optional[str]
    date_of_birth: Optional[date]
    gender: Optional[str]

class HospitalisationDetails(BaseModel):
    hospital_name: Optional[str]
    diagnosis: Optional[str]
    date_of_admission: Optional[date]
    date_of_discharge: Optional[date]

class ClaimAmounts(BaseModel):
    pre_hospitalisation_expenses: Optional[int]
    hospitalisation_expenses: Optional[int]
    post_hospitalisation_expenses: Optional[int]

class ClaimForm(BaseModel):
    primary_insured: PrimaryInsured
    hospitalized_person: HospitalizedPerson
    hospitalisation_details: HospitalisationDetails
    claim_amounts: ClaimAmounts
