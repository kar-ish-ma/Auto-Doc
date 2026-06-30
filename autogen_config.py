# autogen_config.py
import google.generativeai as genai

# configure Gemini key once here
genai.configure(api_key="AIzaSyCxIGEhHseml0CF-kOQPQHRXlwH5V5Fzj4")

def run_gemini(prompt, model="gemini-2.5-flash"):
    model_obj = genai.GenerativeModel(model)
    response = model_obj.generate_content(prompt)
    return response.text.strip()
