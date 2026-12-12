import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_plan(question):
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"Is research question ko 4-5 chote sub-tasks me todo, sirf list me do: {question}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: Gemini se jawab nahi aaya. Wajah: {str(e)}"
