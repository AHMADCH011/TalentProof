import uuid
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv(r"D:\AI Interview Platform\.env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Store sessions in memory
sessions = {}


def generate_questions(role, experience, difficulty):
    num_questions = {"easy": 3, "medium": 5, "hard": 7}.get(difficulty.lower(), 5)

    prompt = f"""You are a professional technical interviewer.
Generate exactly {num_questions} interview questions for the following:
- Role: {role}
- Experience Level: {experience}
- Difficulty: {difficulty}

Return ONLY a valid JSON array of strings. No explanation, no markdown, no extra text.
Example format: ["Question 1?", "Question 2?", "Question 3?"]"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a professional interviewer. Return only valid JSON arrays."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=1000,
        temperature=0.7,
    )

    content = response.choices[0].message.content.strip()
    content = content.replace("```json", "").replace("```", "").strip()
    questions = json.loads(content)
    return questions


def evaluate_answer(question, answer, role, experience):
    """Use LLM to evaluate the answer and give feedback."""
    prompt = f"""You are a professional interviewer evaluating a candidate for a {role} position ({experience} level).

Question: {question}
Candidate's Answer: {answer}

Provide a brief evaluation (2-3 sentences) and a score out of 10.
Return ONLY valid JSON in this format:
{{"evaluation": "your evaluation here", "score": 7}}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a professional interviewer. Return only valid JSON."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=300,
        temperature=0.5,
    )

    content = response.choices[0].message.content.strip()
    content = content.replace("```json", "").replace("```", "").strip()
    result = json.loads(content)
    return result.get("evaluation", "Answer recorded."), result.get("score", 5)


def create_session(role, experience, difficulty):
    session_id = str(uuid.uuid4())
    questions = generate_questions(role, experience, difficulty)

    sessions[session_id] = {
        "session_id": session_id,
        "role": role,
        "experience": experience,
        "difficulty": difficulty,
        "questions": questions,
        "answers": [],
        "evaluations": [],
        "current_index": 0,
        "score": 0,
        "completed": False
    }

    return {
        "session_id": session_id,
        "questions": questions
    }


def submit_answer(session_id, answer):
    session = sessions.get(session_id)

    if not session:
        return {"error": "Session not found"}

    if session["completed"]:
        return {
            "error": "Interview already completed",
            "completed": True,
            "score": session["score"]
        }

    if session["current_index"] >= len(session["questions"]):
        session["completed"] = True
        return {
            "error": "No more questions",
            "completed": True,
            "score": session["score"]
        }

    current_question = session["questions"][session["current_index"]]

    evaluation, score = evaluate_answer(
        current_question,
        answer,
        session["role"],
        session["experience"]
    )

    session["answers"].append(answer)
    session["evaluations"].append(evaluation)
    session["score"] += score
    session["current_index"] += 1

    completed = session["current_index"] >= len(session["questions"])
    session["completed"] = completed

    if completed:
        next_question = None
        evaluation_msg = f"Interview Completed 🎉 {evaluation}"
    else:
        next_question = session["questions"][session["current_index"]]
        evaluation_msg = evaluation

    return {
        "question": current_question,
        "evaluation": evaluation_msg,
        "score": session["score"],
        "next_question_index": session["current_index"],
        "next_question": next_question,
        "completed": completed
    }


def get_report(session_id):
    session = sessions.get(session_id)

    if not session:
        return {"error": "Session not found"}

    return {
        "session_id": session["session_id"],
        "role": session["role"],
        "experience": session["experience"],
        "difficulty": session["difficulty"],
        "score": session["score"],
        "questions_answered": len(session["answers"]),
        "total_questions": len(session["questions"]),
        "completed": session["completed"],
        "questions": session["questions"],
        "answers": session["answers"],
        "evaluations": session["evaluations"]
    }


def get_session(session_id):
    return sessions.get(session_id)