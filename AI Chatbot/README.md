# AI Chatbot LLM

A simple Streamlit-based AI chatbot project structure for connecting to OpenAI.

## Project structure

ai-chatbot-llm/
├── app.py                  # Main Streamlit app
├── config.py               # API config & constants
├── requirements.txt        # Dependencies
├── .env                    # API key (hidden)
├── .gitignore              # Ignore sensitive files
├── utils/                  # Helper functions
│   ├── __init__.py
│   ├── llm_handler.py      # LLM response logic
│   └── memory.py           # Chat memory handling
├── components/             # UI components (clean code)
│   ├── __init__.py
│   └── chat_ui.py
├── data/                   # (future use)
│   └── sample.txt
└── README.md               # Project explanation

## Setup

1. Create a Python virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env` and set `OPENAI_API_KEY`.
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Notes

- `config.py` reads environment variables for OpenAI settings.
- `utils/llm_handler.py` handles the OpenAI ChatCompletion request.
- `utils/memory.py` keeps a simple in-session chat history.
- `components/chat_ui.py` renders the chat interface.
