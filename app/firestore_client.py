import firebase_admin
from firebase_admin import credentials, firestore
import datetime

MY_PROJECT_ID = 'ai-job-interview-coach-478717'

print(f"LOADING FIRESTORE CLIENT FOR: {MY_PROJECT_ID}")

if not firebase_admin._apps:
    cred = credentials.ApplicationDefault()

    firebase_admin.initialize_app(cred, {
        'projectId': MY_PROJECT_ID,
    })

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
        print(f"SUCCESS! Saved with ID: {doc_ref.id}")
        return doc_ref.id
        
    except Exception as e:
        print(f"CRITICAL DATABASE ERROR: {e}")
        return None