import random

def check_clinic_vacancy() -> bool:
    """Simulates checking the student clinic database for today's availability."""
    # Let's say there is a 60% chance they have open slots today
    return random.random() < 0.6

def match_with_timetable() -> str:
    """Simulates checking the student's lecture schedule to find a free hour."""
    return "Matched with free period at 2:00 PM."

def no_vacancy_override() -> str:
    """Handles cases where the clinic is full (e.g., booking for tomorrow or referring to UMMC)."""
    return "Clinic full. Override triggered: Slot secured at UM Medical Centre for 4:00 PM."

def reserve_appointment_slot(time_slot_details: str) -> str:
    """Finalizes the booking in the database."""
    return f"Appointment Confirmed: {time_slot_details}"

def execute_routine_protocol(session_id: str, acuity_level: int) -> dict:
    """
    Orchestrates the entire Routine Scheduling block from the flowchart.
    """
    has_vacancy = check_clinic_vacancy()
    actions_taken = []
    
    if has_vacancy:
        actions_taken.append("Checked Vacancy: Slots Available.")
        actions_taken.append(match_with_timetable())
        actions_taken.append(reserve_appointment_slot("2:00 PM at Student Clinic"))
    else:
        actions_taken.append("Checked Vacancy: Clinic Full.")
        actions_taken.append(no_vacancy_override())
        actions_taken.append(reserve_appointment_slot("4:00 PM at UM Medical Centre"))
        
    return {
        "protocol": f"Category {acuity_level} Routine",
        "has_vacancy": has_vacancy,
        "actions_completed": actions_taken
    }