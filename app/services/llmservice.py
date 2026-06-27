import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_interview_questions(
    role: str,
    experience: int,
    difficulty: str = "medium"
):
    prompt = f"""
    You are an expert technical interviewer.

    Generate 5 interview questions for a
    {role} with {experience} years of experience.

    Difficulty Level: {difficulty}

    Requirements:
    - Questions should be practical.
    - Questions should match the experience level.
    - Return only the questions.
    - Number the questions.
    """

    response = llm.invoke(prompt)

    return response.content


def evaluate_answer(
    question: str,
    answer: str
):
    prompt = f"""
    You are a senior technical interviewer.

    Interview Question:
    {question}

    Candidate Answer:
    {answer}

    Evaluate the answer and provide:

    1. Score out of 10
    2. Strengths
    3. Weaknesses
    4. Suggestions for improvement

    Format the response clearly.
    """

    response = llm.invoke(prompt)

    return response.content


def generate_followup_question(
    previous_question: str,
    candidate_answer: str
):
    prompt = f"""
    You are conducting a technical interview.

    Previous Question:
    {previous_question}

    Candidate Answer:
    {candidate_answer}

    Generate ONE relevant follow-up interview question.

    Return only the question.
    """

    response = llm.invoke(prompt)

    return response.content


def generate_interview_feedback(
    role: str,
    questions_and_answers: list
):
    formatted_data = ""

    for index, qa in enumerate(questions_and_answers, start=1):
        formatted_data += f"""
        Question {index}:
        {qa['question']}

        Answer:
        {qa['answer']}
        """

    prompt = f"""
    You are a professional interview evaluator.

    Candidate Role:
    {role}

    Interview Data:
    {formatted_data}

    Provide:

    1. Overall Score (/10)
    2. Technical Knowledge Score
    3. Communication Score
    4. Problem Solving Score
    5. Strengths
    6. Areas for Improvement
    7. Hiring Recommendation

    Format the response professionally.
    """

    response = llm.invoke(prompt)

    return response.content
def evaluate_answer(question: str, answer: str):

    prompt = f"""
    You are a technical interviewer.

    Question:
    {question}

    Candidate Answer:
    {answer}

    Return response in this format:

    Score: (0-10)
    Strengths: ...
    Weaknesses: ...
    Feedback: ...
    """

    response = llm.invoke(prompt)

    return response.content
import re

def extract_score(text: str) -> int:
    match = re.search(r"Score:\s*(\d+)", text)
    return int(match.group(1)) if match else 0
def generate_resume_questions(resume_text: str, role: str):

    prompt = f"""
    You are an AI technical interviewer.

    Candidate Role: {role}

    Resume:
    {resume_text}

    Based on this resume, generate 8 personalized interview questions.

    Focus on:
    - Skills mentioned
    - Projects
    - Technologies used
    - Real-world experience

    Return only questions.
    """

    response = llm.invoke(prompt)
    return response.content