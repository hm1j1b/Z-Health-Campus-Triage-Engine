import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

load_dotenv()

# The strict JSON structure required for the output
class PatientAcuity(BaseModel):
    symptoms: list[str] = Field(description="List of symptoms extracted from the text")
    acuity_level: int = Field(description="1 for life-threatening emergency, 2-4 for routine")
    is_emergency: bool = Field(description="True if acuity_level is 1, else False")
    summary: str = Field(description="A brief medical summary")

def analyze_symptoms(transcribed_text: str) -> PatientAcuity:
    """GLM Reasoning Engine to assess acuity level."""
    
    # The real GLM Reasoning Engine connection
    llm = ChatOpenAI(
        api_key=os.getenv("Z_AI_API_KEY"),
        base_url=os.getenv("Z_AI_BASE_URL"),
        model="glm-5.1", 
        temperature=0.1
    )
    
    structured_llm = llm.with_structured_output(PatientAcuity)
    
    prompt = f"""
    You are the core reasoning engine for a university health clinic.
    Analyze the following student input, extract the symptoms, and assess the acuity level.
    
    Acuity Level 1: Life-threatening (e.g., severe chest pain, unconsciousness, heavy bleeding).
    Acuity Level 2-4: Routine / Non-critical (e.g., headache, fever, sprain, general checkup).
    
    Student Input: "{transcribed_text}"
    """
    
    return structured_llm.invoke(prompt)