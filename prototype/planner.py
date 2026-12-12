import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_plan(question):
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"Break down this research question into 4-5 clear sub-tasks, return only as a numbered list: {question}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: Failed to get response from Gemini. Reason: {str(e)}"
