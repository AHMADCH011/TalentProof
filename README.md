# TalentProof

An AI-powered interview platform that generates interview questions and evaluates candidate answers using large language models.

## Features

- AI-generated interview questions tailored to the role
- Automated answer evaluation and scoring
- Full-stack web application with a modern React/Next.js frontend

## Tech Stack

**Frontend**
- React / Next.js

**Backend**
- FastAPI (Python)
- SQLAlchemy + PostgreSQL (via `psycopg2-binary`)
- JWT authentication (`python-jose`, `passlib[bcrypt]`)
- Pydantic for data validation

**AI**
- Groq API (`llama-3.3-70b-versatile`) for question generation and answer evaluation

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL database
- Groq API key

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
# Set up your .env file with DATABASE_URL, GROQ_API_KEY, and JWT secrets
uvicorn main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## Environment Variables

Create a `.env` file in the backend directory with:
```
DATABASE_URL=your_postgres_connection_string
GROQ_API_KEY=your_groq_api_key
SECRET_KEY=your_jwt_secret
```

## License

This project is licensed under the MIT License.