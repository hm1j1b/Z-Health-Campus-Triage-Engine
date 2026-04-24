from app.utils import encryption

def generate_final_payload(session_id: str, medical_brief: str, action_plan: list) -> dict:
    """
    Executes the 'Generate JSON Medical Brief' and 'Create Encrypted Student Plan' blocks.
    Routes the correct data formats to the respective dashboards.
    """
    
    # 1. Generate the Medical Brief (Routed to Doctor Dashboard)
    doctor_dashboard_brief = {
        "session_id": session_id,
        "clinical_summary": medical_brief,
        "system_actions_taken": action_plan,
        "status": "Awaiting Physician Review"
    }

    # 2. Create the Student Plan
    student_plan_raw = {
        "instructions": "Please follow the system-generated action plan immediately.",
        "steps": action_plan
    }
    
    # 3. Encrypt the Student Plan (Routed to Student Notification)
    secure_student_token = encryption.encrypt_plan(student_plan_raw)

    # 4. Return the final, bifurcated output
    return {
        "doctor_dashboard": doctor_dashboard_brief,
        "student_notification": {
            "secure_token": secure_student_token
        }
    }