import random

def check_patient_responsive() -> bool:
    """
    Simulates checking if the patient is still responsive.
    In the real app, this would push a notification asking the student to tap a button.
    """
    # For hackathon demo purposes, we will simulate this. 
    # Let's say there is an 80% chance they are responsive.
    return random.random() < 0.8

def trigger_emergency_overrule() -> str:
    """Bypasses normal queue and alerts the nearest on-call doctor."""
    return "Emergency Overrule Activated: On-call doctor paged."

def alert_campus_security() -> str:
    """Pings campus security with the student's last known GPS location."""
    # Using coordinates near Universiti Malaya for the demo!
    mock_gps = "3.1209° N, 101.6538° E" 
    return f"Campus Security Alerted at GPS {mock_gps}."

def notify_nurse_dashboard() -> str:
    """Updates the nurse's UI with the incoming critical patient."""
    return "Nurse Dashboard Updated with Category 1 alert."

def execute_emergency_protocol(session_id: str) -> dict:
    """
    Orchestrates the entire Emergency Protocol block from the flowchart.
    """
    is_responsive = check_patient_responsive()
    actions_taken = []
    
    if is_responsive:
        actions_taken.append(trigger_emergency_overrule())
    else:
        actions_taken.append(alert_campus_security())
        
    # Both paths converge here in the flowchart
    actions_taken.append(notify_nurse_dashboard())
    
    return {
        "protocol": "Category 1 Emergency",
        "patient_responsive": is_responsive,
        "actions_completed": actions_taken
    }