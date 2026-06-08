from openai import OpenAI
from dotenv import load_dotenv
from predefined_answers import answers
import os

load_dotenv()

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY")
)

def get_answer(question, resume_text, history):

    question_lower = question.lower()

    for key, value in answers.items():

        if key in question_lower:
            return value

    context = ""

    for item in history[-5:]:

        context += f"""
Question: {item['question']}
Answer: {item['answer']}
"""

    prompt = f"""
Resume:
{resume_text[:2500]}

Previous Interview Context:
{context}

Current Question:
{question}

Instructions:

- Use previous context if current question refers to it.
- If interviewer asks follow-up questions, connect them properly.
- Answer professionally.
- Keep answer under 100 words.
- Use resume details when relevant.
"""

    response = client.chat.completions.create(
        model="meta/llama-3.3-70b-instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=150
    )

    return response.choices[0].message.content