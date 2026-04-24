from fastapi import FastAPI
from pydantic import BaseModel
from app.agents.reasoning_engine import analyze_symptoms
from app.agents import output_gen
from app.database import session
from app.services import emergency, routine, security

app = FastAPI(title="Health Workflow Agent API")

# Turn on the database when the server starts
session.init_db()

class PatientInput(BaseModel):
    student_id: str
    transcribed_text: str

@app.get("/")
def read_root():
    return {"status": "Z-Health Server is running smoothly!"}

@app.post("/process-health-check")
async def health_workflow(patient_data: PatientInput):
    
    # 0. SECURITY PROCESSING (The Front Door)
    # Scrub the text of any sensitive IDs or phone numbers
    safe_text = security.de_identify_data(patient_data.transcribed_text)
    
    # 1. CREATE STATE (Database)
    # Notice we are now saving the 'safe_text', not the raw text!
    session_id = session.create_session(
        patient_data.student_id, 
        safe_text
    )
    
    # 2. GLM REASONING ENGINE 
    analysis = analyze_symptoms(safe_text)
    
    # 3. UPDATE STATE
    session.update_session_state(
        session_id=session_id,
        acuity=analysis.acuity_level,
        is_emergency=analysis.is_emergency,
        status="Triaged"
    )
    
    # 4. BRANCHING LOGIC
    if analysis.is_emergency:
        protocol_result = emergency.execute_emergency_protocol(session_id)
        action_plan = protocol_result["actions_completed"]
    else:
        protocol_result = routine.execute_routine_protocol(session_id, analysis.acuity_level)
        action_plan = protocol_result["actions_completed"]
    
    # 5. OUTPUT GENERATION
    # This fulfills the final blocks of your flowchart
    final_payload = output_gen.generate_final_payload(
        session_id=session_id,
        medical_brief=analysis.summary,
        action_plan=action_plan
    )
    
    return final_payload