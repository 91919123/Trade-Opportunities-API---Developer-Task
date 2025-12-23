Trade Opportunities API 🚀

A FastAPI-based backend service that analyzes Indian market sectors and generates AI-powered trade opportunity reports using OpenAI LLMs.
The API accepts a sector name, gathers market context, analyzes it using OpenAI, and returns a structured Markdown report.

📌 Features

✅ Single API endpoint for sector analysis

🤖 OpenAI LLM integration for intelligent market insights

📄 Markdown-formatted analysis report

🔐 Bearer Token Authentication

⏱ Rate limiting (per IP)

🛡 Input validation & error handling

💾 In-memory only (no database)

📘 Auto-generated Swagger documentation


🧠 Tech Stack

Backend Framework: FastAPI

AI Model: OpenAI (GPT-4o-mini)

Authentication: HTTP Bearer Token

Rate Limiting: SlowAPI

Environment Management: python-dotenv

Language: Python 3.10+



📁 Project Structure

APPSCRIP_ASSESSIMENT/
│
├── main.py                # FastAPI entry point
├── auth.py                # Authentication logic
├── .env                   # Environment variables
│
├── services/
│   ├── ai.py              # OpenAI integration
│   ├── search.py          # Market data source
│   └── __init__.py
│
├── utils/
│   ├── validator.py       # Input validation
│   └── __init__.py
│
└── README.md


📘 API Documentation (Swagger)

Open in browser:
http://127.0.0.1:8000/docs


Swagger UI provides:

Endpoint testing

Authorization handling

Request/response inspection


🔐 Authentication

This API uses Bearer Token Authentication.

Token
appscrip-secret

🔎 API Endpoint
Analyze Sector

Endpoint:
GET /analyze/{sector}
Ex:
GET /analyze/technology


🛡 Security & Validation

✔ Bearer token authentication

✔ Rate limiting to prevent abuse

✔ Input validation (sector must be alphabetic)

✔ Sensitive keys stored in environment variables
