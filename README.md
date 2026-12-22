# TripMate AI

Multi-agent AI travel planner built with **FastAPI**, **LangGraph**, and **Groq** (`openai/gpt-oss-20b`). Both the frontend and backend are served from a single server so you can share one public URL.

## Live Deployment (One-Click)

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/ramachandravarma2006-lgtm/TripMate-AI)

When deploying, set the `GROQ_API_KEY` environment variable. Once deployed, Render gives you a single public URL serving:

- `/` — TripMate AI Web App (Frontend)
- `/health` — Backend health check
- `/plan-trip` — Multi-agent trip planning API (`POST`)
- `/docs` — Interactive Swagger API documentation

You can also deploy directly to **Railway** or any Python host using the included `Procfile`:

```text
uvicorn main:app --host 0.0.0.0 --port $PORT
```

## Run Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```
3. Start the full-stack app:
   ```bash
   uvicorn main:app --reload
   ```
4. Open http://127.0.0.1:8000/ in your browser.
