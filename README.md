# LLM-Powered Prompt Router

## Setup
1. Clone the repo
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate`
4. Install: `pip install -r requirements.txt`
5. Create `.env` file with: `GROQ_API_KEY=your_key_here`

## Run
```bash
python main.py
```

## Test
```bash
python tests/test_messages.py
```

## How it works
1. User sends a message
2. Classifier LLM detects intent (code/data/writing/career/unclear)
3. Router selects the matching expert persona
4. Expert LLM generates a high-quality response
5. Everything is logged to route_log.jsonl