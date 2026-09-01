# AI Symptom Checker

A lightweight educational prototype that uses a Streamlit chat interface and a Groq-backed language model to analyze symptom text and provide a general summary of possible conditions and urgency.

## What the application currently does

This project accepts user-entered symptoms such as:

- fever, cough, fatigue
- chest pain, difficulty breathing
- headache, nausea

It then:

1. maps the symptoms to a set of probable conditions using keyword matching
2. assesses the urgency level as HIGH, MODERATE, or LOW
3. sends the combined findings to a Groq LLM for a natural-language response
4. displays the response in a simple chat UI

## Current architecture

This project is intentionally simple and is not a production-grade medical diagnostic system.

The current structure is:

- `app.py`: Streamlit frontend and chat UI
- `agent.py`: orchestration logic for the Groq LLM and tool calls
- `tools.py`: rule-based symptom mapping and severity detection
- `test_tools.py`: pytest checks for the rule logic

## Technologies used

- Python 3.10+
- Streamlit
- LangChain
- LangChain Groq integration
- Groq API
- python-dotenv
- pytest

## Project structure

```text
symptom-checker/
├── app.py
├── agent.py
├── tools.py
├── test_tools.py
├── .gitignore
├── .env.example
├── requirements.txt
├── README.md
└── venv/                  # local environment only; ignored by git
```

## Setup instructions

1. Clone the repository.
2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the environment:

On macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```powershell
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a local `.env` file from `.env.example` and add your Groq API key.

## Environment variable setup

Copy the example file:

```bash
copy .env.example .env
```

Then update `.env` with the real value for:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Important:

- do not commit real API keys
- keep `.env` local only
- `.env` is ignored by git

## How to run the Streamlit application

```bash
streamlit run app.py
```

Then open the local URL that Streamlit prints in the terminal.

## How to run tests

```bash
pytest -q
```

## Important safety notice

This project is an educational prototype and is not a medical diagnosis system.

It is not intended to replace professional medical care, clinical assessment, or emergency evaluation. Any serious symptoms, sudden deterioration, or emergency conditions should be treated immediately by a qualified healthcare professional.

This application is designed for learning and demonstration purposes only.
