import firebase_admin
from firebase_admin import credentials, firestore
import datetime

# --- HARDCODED PROJECT ID ---
MY_PROJECT_ID = 'ai-job-interview-coach-478717'

print(f"🔥 LOADING FIRESTORE CLIENT FOR: {MY_PROJECT_ID}")

# Initialize App (Only if not already initialized)
if not firebase_admin._apps:
    cred = credentials.ApplicationDefault()
    # This is where we set the Project ID correctly
    firebase_admin.initialize_app(cred, {
        'projectId': MY_PROJECT_ID,
    })

# FIX: Removed the 'project' argument that caused the crash.
# It will automatically use the ID we set in initialize_app above.
db = firestore.client()

def save_interview_session(job_title, experience, skills, results, stats):
    print(f"\n🚀 SAVING DATA TO PROJECT: {MY_PROJECT_ID} ...")

    try:
        doc_ref = db.collection("interviews").document()
        
        data = {
            "timestamp": datetime.datetime.now(),
            "job_title": job_title,
            "experience": experience,
            "skills": skills,
            "score_summary": stats,
            "qa_pairs": results
        }
        
        doc_ref.set(data)
        print(f"✅ SUCCESS! Saved with ID: {doc_ref.id}")
        return doc_ref.id
        
    except Exception as e:
        print(f"❌ CRITICAL DATABASE ERROR: {e}")
        return None