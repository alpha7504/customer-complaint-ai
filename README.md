# AI-Powered Customer Complaint Management System

## Tech Stack

- React (Frontend)
- FastAPI (Backend)
- Groq LLM
- PostgreSQL
- SQLAlchemy
- Axios

## Features

- AI Complaint Generation
- AI Complaint Editing
- Structured Complaint Extraction
- Complaint Risk Assessment
- PostgreSQL Storage

## Project Structure

```
frontend/
backend/
```

## Setup

### Backend

```bash
cd backend

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

## Environment Variables

Create:

```
backend/.env
```

```
GROQ_API_KEY=YOUR_KEY
MODEL_NAME=openai/gpt-oss-20b

DB_HOST=localhost
DB_PORT=5432
DB_NAME=complaints_ai
DB_USER=postgres
DB_PASSWORD=yourpassword
```