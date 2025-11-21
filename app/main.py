import asyncio
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from typing import List 
from .gemini_client import agent 
from .firestore_client import save_interview_session

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate")
async def generate(request: Request, 
                   job_title: str = Form(...),
                   experience: str = Form(...), 
                   skills: str = Form(...)
                   ):
    
    questions_list = agent.generate_questions(job_title, experience, skills)
    
    return templates.TemplateResponse("index.html", {
        "request": request,
        "job_title": job_title,
        "experience": experience,
        "skills": skills,
        "questions": questions_list, 
        "mode": "test" 
    })

@app.post("/evaluate")
async def evaluate(request: Request, 
                   job_title: str = Form(...), 
                   experience: str = Form(default="N/A"), 
                   skills: str = Form(default="N/A"),
                   questions: List[str] = Form(...), 
                   answers: List[str] = Form(...)):
    
    stats = {"correct": 0, "partial": 0, "wrong": 0}

    tasks = []
    for q, a in zip(questions, answers):
        tasks.append(asyncio.to_thread(agent.evaluate_answer, q, a, job_title, experience, skills))
    
    evaluation_results = await asyncio.gather(*tasks)

    results = []
    for i, (feedback, score) in enumerate(evaluation_results):
        q = questions[i]
        a = answers[i]

        if score >= 8:
            color = "#10B981"
            status = "Correct"
            stats["correct"] += 1
        elif score >= 5:
            color = "#F59E0B"
            status = "Partial"
            stats["partial"] += 1
        else:
            color = "#EF4444"
            status = "Wrong"
            stats["wrong"] += 1

        results.append({
            "question": q,
            "user_answer": a,
            "feedback": feedback,
            "score": score,
            "color": color,
            "status": status
        })

    print("💡 Evaluation finished. Calling Database function now...")
    
    # Save to Database
    save_interview_session(job_title, experience, skills, results, stats)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "job_title": job_title,
        "results": results,
        "stats": stats,
        "mode": "result" 
    })