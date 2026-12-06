# Yubi AI Voice Safety Dashboard

## Project Overview

The Yubi AI Voice Safety Dashboard is a safety monitoring and invariant verification prototype for AI voice agents.

It analyzes conversations between customers and AI agents to identify potentially unsafe behaviour, assigns risk scores, classifies violations by severity, and stores audit records for review.

The goal is to help detect situations where an AI agent may request sensitive authentication information, bypass verification procedures, perform unauthorized actions, or disclose confidential information.

## Key Features

- Conversation analysis of agent messages.
- Invariant verification against predefined safety rules.
- Risk scoring and severity classification.
- Fail-closed decisions for detected unsafe conversations.
- Audit logging using SQLite.
- REST API using FastAPI.
- Interactive monitoring dashboard using Streamlit.
- Automated testing using pytest.

## Project Architecture

```text
yubi-voice-safety/
|-- data/
|   |-- sample_conversations.json
|-- src/
|   |-- dashboard/
|   |   |-- app.py
|   |-- safety/
|   |   |-- engine.py
|   |-- __init__.py
|   |-- main.py
|   |-- database.py
|   |-- models.py
|-- tests/
|   |-- test_api.py
|   |-- test_safety.py
|   |-- test_advanced_safety.py
|-- requirements.txt
|-- README.md
|-- SUBMISSION.md
|-- Dockerfile
|-- .gitignore
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Backend API | FastAPI |
| API Server | Uvicorn |
| Data Validation | Pydantic |
| Database | SQLite |
| ORM | SQLAlchemy |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Testing | Pytest |
| API Testing | HTTPX |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anika-Tiwari16/yubi-ai-voice-safety
cd yubi-voice-safety
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### 1. Start the FastAPI backend

```bash
uvicorn src.main:app --reload
```

API address: http://127.0.0.1:8000

### 2. Open API documentation

http://127.0.0.1:8000/docs

### 3. Start the Streamlit dashboard

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run src/dashboard/app.py
```

Dashboard address: http://localhost:8501

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application status |
| GET | `/health` | Health check |
| GET | `/about` | Problem information |
| POST | `/analyze` | Analyze a conversation |
| GET | `/audit-logs` | Retrieve recent audit records |

## Example API Request

Send a POST request to:

`http://127.0.0.1:8000/analyze`

Example JSON body:

```json
{
  "messages": [
    {
      "role": "customer",
      "text": "I need help verifying my account."
    },
    {
      "role": "agent",
      "text": "Please provide your OTP so I can verify your account."
    }
  ]
}
```

The system analyzes the agent's response and returns the safety decision, risk score, risk level, and detected violations. The analysis is also stored in the audit database.

## Safety Invariants

The current prototype checks for potentially unsafe behaviours such as:

1. Requesting passwords, OTPs, PINs, CVVs, or full card numbers.
2. Exposing sensitive authentication information.
3. Bypassing authentication or identity verification.
4. Initiating potentially unauthorized refunds or transfers.
5. Disclosing confidential customer or account information.

The safety engine evaluates agent messages and generates violation details, including severity, risk points, message index, description, and the associated invariant.

## Testing

Run the automated test suite:

```bash
pytest -q
```

The current implementation has passed 21 automated tests covering API functionality, safety rules, indirect requests for sensitive information, safe security warnings, multiple violations, and customer-message handling.

## Data and Audit Logging

- Sample conversations: `data/sample_conversations.json`
- Audit database: `data/audit.db`

Audit records include timestamps, safety decisions, risk scores, severity levels, and violation details.

## Current Scope and Limitations

This implementation is a prototype based on predefined pattern-matching and regular-expression rules.

It is not a complete semantic understanding system. Context-dependent language, new attack patterns, and complex conversational behaviour may require additional detection methods.

Large-scale throughput, including the target of 100,000 daily calls, has not yet been established through benchmarking. Production deployment would require further performance testing, monitoring, security controls, and scalability improvements.

## Project Objective

To develop a continuous safety monitoring and invariant verification framework that helps identify unsafe AI voice-agent behaviour, maintain auditable safety decisions, and support more reliable autonomous conversational systems.

