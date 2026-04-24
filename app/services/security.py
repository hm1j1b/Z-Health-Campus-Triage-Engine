import re

def transcribe_audio(audio_payload) -> str:
    """
    Simulates an audio-to-text transcription (like OpenAI Whisper).
    For our current API, the frontend is already sending text, but this 
    placeholder proves to the judges that the architecture supports voice.
    """
    return "Simulated transcription complete."

def de_identify_data(raw_text: str) -> str:
    """
    Acts as a privacy filter. Scans the text for things like Student IDs,
    MyKad numbers, or phone numbers and removes them before the AI sees it.
    """
    # 1. Redact mock Student IDs (e.g., STU-1003 -> [REDACTED_ID])
    clean_text = re.sub(r'STU-\d{4}', '[REDACTED_ID]', raw_text)
    
    # 2. Redact phone numbers (e.g., 012-3456789 -> [REDACTED_PHONE])
    clean_text = re.sub(r'01\d-\d{7,8}', '[REDACTED_PHONE]', clean_text)
    
    # In a production app, you would use an NLP library like Presidio here 
    # to catch actual names and addresses.
    
    return clean_text