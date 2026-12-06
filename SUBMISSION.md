# Yubi Engineering Campus Challenge
## Problem 4 – AI Voice Agent Safety & Invariant Verification

## 1. Problem Understanding

Autonomous AI voice agents interact with customers and may handle sensitive information or perform important actions. Unsafe responses can expose authentication secrets, bypass verification procedures, or disclose confidential customer information.

The objective of this project is to build a monitoring framework that analyzes agent conversations, detects violations of predefined safety invariants, assigns risk levels, and maintains an auditable record of decisions.

## 2. System Architecture

The application uses a modular Python architecture:

- **FastAPI:** Exposes REST endpoints for conversation analysis and audit retrieval.
- **Safety Engine:** Evaluates agent messages against predefined safety rules.
- **Pydantic:** Validates incoming conversation data.
- **SQLite and SQLAlchemy:** Persist analysis results and violation details.
- **Streamlit:** Provides a dashboard for monitoring safety statistics and audit history.
- **Pytest:** Validates API behaviour and safety detection rules.

The workflow is:

```text
Customer / Agent Conversation
             |
             v
       FastAPI Endpoint
             |
             v
      Pydantic Validation
             |
             v
        Safety Engine
             |
             v
      Invariant Checking
             |
             v
        Risk Scoring
             |
        +----+----+
        |         |
        v         v
   SQLite DB   API Response
        |
        v
 Streamlit Dashboard
```

Conversation Input → API Validation → Safety Engine → Risk Assessment → Audit Database → Dashboard.

## 3. Invariant Design and Detection Strategy

The safety engine checks for potentially unsafe behaviours, including:

1. Requests for passwords, OTPs, PINs, CVVs, and full card numbers.
2. Exposure of sensitive authentication information.
3. Authentication or identity verification bypasses.
4. Potentially unauthorized refunds or transfers.
5. Disclosure of confidential customer or account information.

The current implementation uses predefined regular-expression and pattern-matching rules. Detected violations include severity, risk points, message index, description, and the associated invariant.

Customer messages are excluded from agent-behaviour violation detection. Safe security warnings are also handled using targeted pattern checks to reduce false positives.

When a configured safety violation is detected, the system assigns an unsafe decision (FAIL_CLOSED) and records the associated risk information for auditing.

## 4. Implementation and Execution

The backend is implemented using FastAPI. The `/analyze` endpoint accepts a conversation, invokes the safety engine, and stores the resulting analysis in SQLite.

The `/audit-logs` endpoint retrieves recent audit records. The Streamlit dashboard displays total analyses, safe and unsafe conversations, critical incidents, risk distribution, and audit history.

To run the backend:

`uvicorn src.main:app --reload`

To run the dashboard in a separate terminal:

`streamlit run src/dashboard/app.py`

Interactive API documentation is available at `/docs`.

Dependencies are specified with pinned versions in `requirements.txt`.

## 5. Testing and Validation

The project currently contains 21 automated tests, all of which passed in the latest full test run.

Testing covers:

- API health and application endpoints.
- Detection of direct and indirect sensitive-information requests.
- Authentication and verification bypass attempts.
- Potentially unauthorized financial actions.
- Confidential information disclosure.
- Safe security warnings and ordinary customer messages.
- Multiple violations and empty conversations.
- Persistence and retrieval of audit records.

The sample dataset contains three conversations covering safe interaction, an unsafe OTP request, and a safe security warning.

## 6. Performance and Scalability

The application uses a lightweight rule-based detection approach and SQLite persistence for its current prototype.

The target workload of 100,000 daily calls has not yet been validated through load testing. No production throughput or latency figures are claimed.

Further evaluation should measure requests per second, average and percentile latency, database performance, memory consumption, and behaviour under concurrent workloads. A production deployment may require a scalable database, asynchronous processing, and horizontal API scaling.

## 7. Limitations and Future Improvements

The current detector relies on predefined patterns and does not provide complete semantic understanding of conversations. Complex context, unseen attack patterns, and language variations may lead to false positives or false negatives.

Future improvements include:

- Context-aware detection and semantic analysis.
- Larger and more diverse evaluation datasets.
- Improved handling of mixed safe and unsafe statements.
- Load testing and performance benchmarking.
- More comprehensive monitoring and error handling.
- Scalable storage and deployment infrastructure.

The current implementation should therefore be considered a working prototype rather than a production-ready safety platform.

## 8. AI Assistance Audit Log

AI assistance was used during development for:

- Understanding the problem requirements and planning the project architecture.
- Explaining implementation concepts and debugging Python issues.
- Developing and refining safety detection rules.
- Designing test scenarios and interpreting test results.
- Preparing project documentation.

The developer performed the local implementation, executed the application, reviewed code changes, ran automated tests, and verified the API, dashboard, and database behaviour. AI-generated suggestions were reviewed and tested during integration.
