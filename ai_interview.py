
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=API_KEY)


def generate_questions(role, level, count=5):

    prompt = f"""
    Act as a professional technical interviewer.

    Generate exactly {count} interview questions for:
    Job Role: {role}
    Difficulty: {level}

    Include a mixture of technical and HR questions.
    Give only the questions, one per line.
    Do not include answers.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    questions = [
        line.strip().lstrip("0123456789.):- ")
        for line in response.text.splitlines()
        if line.strip()
    ]

    return questions[:count]


def evaluate_answer(role, question, answer):

    prompt = f"""
    Act as a professional interview evaluator.

    Job Role: {role}
    Interview Question: {question}
    Candidate Answer: {answer}

    Evaluate the answer based on:
    1. Relevance
    2. Technical correctness
    3. Clarity
    4. Completeness

    Give your response in this format:

    Score: X/10

    Strengths:
    Explain what was good.

    Improvements:
    Explain what can be improved.

    Better Answer:
    Give an example of a stronger answer.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
