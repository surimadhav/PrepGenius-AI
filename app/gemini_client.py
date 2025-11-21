import os
import re
import google.generativeai as genai

# Configure Gemini
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
MODEL_NAME = "gemini-2.5-flash" 

class InterviewAgent:
    def __init__(self):

        self.system_instruction = """
        You are PrepGenius, an expert technical interviewer agent.
        Your goal is to rigorously test candidates based on their specific experience level.
        
        BEHAVIOR GUIDELINES:
        1. STRICTNESS: You are not a chatbot; you are an evaluator. Do not be overly polite.
        2. ADAPTABILITY: Adjust your complexity based on the user's "Years of Experience".
        3. ANALYTICAL: When evaluating, look for specific keywords and architectural understanding.
        """
        
        self.model = genai.GenerativeModel(
            model_name=MODEL_NAME,
            system_instruction=self.system_instruction
        )

    def generate_questions(self, job_title: str, experience: str, skills: str):
        """
        The Agent analyzes the profile and plans the interview questions.
        """
        prompt = f"""
        Candidate Profile:
        - Role: {job_title}
        - Experience: {experience}
        - Skills: {skills}

        TASK:
        1. Analyze the provided skills and experience.
        2. Generate 5 technical interview questions.
        3. Rules:
           - If Junior: Focus on syntax and definitions.
           - If Senior: Focus on system design and edge cases.
        
        Return ONLY the list of questions separated by newlines. No numbering.
        """

        try:
            response = self.model.generate_content(prompt)
            text = response.text
            questions_list = [line.strip() for line in text.split('\n') if line.strip()]
            return questions_list[:5]
        except Exception as e:
            print(f"Agent Error: {e}")
            return []

    def evaluate_answer(self, question: str, answer: str, job_title: str, experience: str, skills: str):
        """
        The Agent evaluates the answer against the strict persona.
        """
        prompt = f"""
        Context: {job_title} role, {experience} experience.
        Question: {question}
        Candidate Answer: {answer}

        TASK:
        Act as the strict interviewer defined in your system instructions.
        Grade this answer from 0-10.
        
        Output format:
        1. Score (0-10)
        2. Concise Feedback
        """
        try:
            response = self.model.generate_content(prompt)
            text_response = response.text
            
            score = 0
            match = re.search(r"Score.*?(\d+)", text_response, re.IGNORECASE)
            if match:
                score = int(match.group(1))
                
            return text_response, score
            
        except Exception as e:
            return f"Agent Error: {str(e)}", 0

agent = InterviewAgent()