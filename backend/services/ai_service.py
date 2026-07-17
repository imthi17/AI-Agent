import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


class AIService:

    def ask_question(self, dataframe, question):

        preview = dataframe.head(20).to_string()

        prompt = f"""
You are an expert Data Analyst.

Dataset Preview:

{preview}

User Question:

{question}

Answer based ONLY on the dataset.
If information is unavailable, say so.
Provide a short explanation.
"""

        response = model.generate_content(prompt)

        return response.text


ai_service = AIService()