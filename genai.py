import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def get_ai_feedback(resume_text, predicted_role):
    """
    Generates feedback for the resume using Groq API (Llama-3).
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "⚠️ GROQ_API_KEY not found. Please set it in the .env file to enable personalized feedback."
        
    try:
        client = Groq(api_key=api_key)
        
        prompt = f"""
        Act as an expert HR Manager and Career Coach. 
        Analyze the following resume text for the role of "{predicted_role}".
        
        Resume Text:
        {resume_text[:4000]}
        
        Please provide a structured response with:
        1. **Resume Review**: A brief assessment of the candidate's profile.
        2. **Skill Gap Analysis**: What key skills are missing for a {predicted_role}?
        3. **Improvement Suggestions**: Actionable tips to improve the resume.
        4. **Interview Questions**: 3-5 likely interview questions for this profile.
        
        Keep the tone professional and encouraging.
        """
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama3-70b-8192",
        )
        
        response_text = chat_completion.choices[0].message.content
        return response_text + "\n\n*(Generated via Groq Llama-3)*"

    except Exception as e:
        return f"Error fetching AI feedback: {str(e)}"
