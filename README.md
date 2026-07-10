# Aperture — Gemini LLM Application

A simple, clean Streamlit application for interacting with Google's Gemini models — one app for text Q&A, and one for image + text (vision) queries.

## Features

- **Ask Anything** (`app.py`) — direct text-based Q&A powered by `gemini-3.5-flash`
   **Vision Q&A** (`vision.py`) — upload an image, ask a question about it, or let Gemini describe it
- Clean, custom-styled UI (no default Streamlit look)
- Environment-based API key management via `.env`

## Tech Stack

- [Streamlit](https://streamlit.io/) — UI framework
- [google-generativeai](https://pypi.org/project/google-generativeai/) — official Gemini Python SDK
- [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variable management
- [Pillow](https://pypi.org/project/Pillow/) — image handling for the vision app

## Project Structure

```
GeminiLLMAPP/
├── app.py              # Text-only Q&A app
├── vision.py           # Image + text vision app
├── requirements.txt    # Python dependencies
├── .env                # Your API key (not committed to GitHub)
├── .env.example        # Template for environment variables
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pranshu-rai45/gemini-llm-app.git
cd your-repo-name
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey), then create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_api_key_here
```

### 5. Run the apps

Text Q&A app:
```bash
streamlit run app.py
```

Vision (image + text) app:
```bash
streamlit run vision.py
```

## Notes

- Free-tier API keys have request limits (requests per minute/day). If you hit a `429` error, you've exceeded your quota — wait a bit or check your usage at [Google AI Studio](https://aistudio.google.com/).
- Model name may need updating over time as Google deprecates older models — check the [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog) if you get a `404 model not found` error.

## License

This project is open-source and available for personal or educational use.
