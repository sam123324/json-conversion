from app.models.claim_schema import (
    ClaimForm,
    PrimaryInsured,
    HospitalizedPerson,
    HospitalisationDetails,
    ClaimAmounts,
)

def normalize(flat: dict) -> ClaimForm:
    return ClaimForm(
        primary_insured=PrimaryInsured(
            policy_number=flat.get("policy_number"),
            certificate_number = flat.get("certificate_number"),
            name=flat.get("insured_name"),
            address=flat.get("insured_address"),
            city=flat.get("insured_city"),
            state=flat.get("insured_state"),
            pin_code=flat.get("insured_pincode"),
            phone_number=flat.get("insured_phone_number"),
            email=flat.get("insured_email_id"),

        ),
        hospitalized_person=HospitalizedPerson(
            name=flat.get("patient_name"),
            relationship_to_insured=flat.get("patient_relationship"),
            date_of_birth=flat.get("patient_date_of_birth"),
            gender=flat.get("patient_gender"),
        ),
        hospitalisation_details=HospitalisationDetails(
            hospital_name=flat.get("hospital_name"),
            diagnosis=flat.get("diagnosis"),
            date_of_admission=flat.get("date_of_admission"),
            date_of_discharge=flat.get("date_of_discharge"),
        ),
        claim_amounts=ClaimAmounts(
            pre_hospitalisation_expenses=flat.get("pre_hospitalization_expenses"),
            hospitalisation_expenses=flat.get("hospitalization_expenses"),
            post_hospitalisation_expenses=flat.get("post_hospitalization_expenses"),
            # health_checkup_cost=flat.get("health_checkup_cost"),
        )
    )
