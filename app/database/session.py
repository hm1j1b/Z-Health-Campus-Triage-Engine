import sqlite3
import uuid

DB_FILE = "workflow_state.db"

def init_db():
    """Creates the database table if it doesn't exist."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patient_sessions (
            session_id TEXT PRIMARY KEY,
            student_id TEXT,
            transcription TEXT,
            acuity_level INTEGER,
            is_emergency BOOLEAN,
            workflow_status TEXT
        )
    ''')
    conn.commit()
    conn.close()

def create_session(student_id: str, transcription: str) -> str:
    """Starts a new session and returns the ID."""
    session_id = str(uuid.uuid4())
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO patient_sessions (session_id, student_id, transcription, workflow_status)
        VALUES (?, ?, ?, ?)
    ''', (session_id, student_id, transcription, "Processing GLM"))
    conn.commit()
    conn.close()
    return session_id

def update_session_state(session_id: str, acuity: int, is_emergency: bool, status: str):
    """Updates the database as the workflow progresses."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE patient_sessions 
        SET acuity_level = ?, is_emergency = ?, workflow_status = ?
        WHERE session_id = ?
    ''', (acuity, is_emergency, status, session_id))
    conn.commit()
    conn.close()