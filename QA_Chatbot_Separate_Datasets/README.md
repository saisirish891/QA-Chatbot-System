# QA & Chatbot System — Separate Datasets

This project is designed for the assignment:

- IR-based factoid answering
- Knowledge-based QA
- Simple dialogue management
- Answer evaluation
- Frontend + backend using Streamlit and Python

## Important: separate datasets

### 1. IR-based Factoid QA
File:
`data/ir_factoid_dataset.json`

Contains:
- documents/passages
- questions
- expected factoid answers

The IR module retrieves relevant passages and extracts the answer.

### 2. Knowledge-based QA
File:
`data/knowledge_base.json`

Contains structured:
`subject -> relation -> object`

Example:
`India -> capital -> New Delhi`

The knowledge QA module queries this structured knowledge base.

## Project structure

```text
QA_Chatbot_Separate_Datasets/
├── app.py
├── requirements.txt
├── backend/
│   ├── __init__.py
│   ├── ir_qa.py
│   ├── knowledge_qa.py
│   ├── chatbot.py
│   └── evaluation.py
├── data/
│   ├── ir_factoid_dataset.json
│   └── knowledge_base.json
├── evaluation/
│   └── evaluation_summary.md
└── frontend/
    └── frontend_notes.md
```

## Run in VS Code — Windows PowerShell

Open the extracted folder in VS Code.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

## Frontend

Streamlit provides the frontend with four sections:

1. IR-Based Factoid QA
2. Knowledge-Based QA
3. Chatbot
4. Evaluation

## Backend

The backend modules are:

- `ir_qa.py` — passage retrieval and factoid extraction
- `knowledge_qa.py` — structured knowledge lookup
- `chatbot.py` — dialogue management
- `evaluation.py` — evaluation metrics

## Sample IR questions

```text
Who developed Python?
When was Python first released?
What is the capital of India?
Who founded Google?
What is the largest planet?
Who invented the telephone?
```

## Sample knowledge questions

```text
Who developed Python?
What is the capital of India?
Bengaluru is the capital of which state?
Who founded Google?
When was Mahatma Gandhi born?
What is the currency of India?
What is Earth's natural satellite?
```

## Dialogue examples

```text
Hello
My name is Sirisha
What is my name?
Who developed Python?
What did I ask?
Thank you
```

## Assignment mapping

| Requirement | Project implementation |
|---|---|
| Retrieve relevant passages | `backend/ir_qa.py` |
| Extract factoid answers | `backend/ir_qa.py` |
| Query structured knowledge | `backend/knowledge_qa.py` |
| Simple conversation | `backend/chatbot.py` |
| Evaluate quality | `backend/evaluation.py` |
| Frontend | Streamlit |
| Backend | Python modules |
| IR dataset | `data/ir_factoid_dataset.json` |
| Knowledge dataset | `data/knowledge_base.json` |

## Evaluation

The Evaluation tab calculates:
- IR Exact Match
- Knowledge Exact Match
- Overall Accuracy
- Per-question results

The project uses exact match because the dataset contains short factoid answers.

## Conclusion

The system demonstrates two distinct QA approaches using separate datasets. IR-based QA finds an answer from unstructured passages, while knowledge-based QA retrieves an object from structured subject-relation-object facts. The Streamlit interface combines both systems with a simple chatbot and evaluation module.
