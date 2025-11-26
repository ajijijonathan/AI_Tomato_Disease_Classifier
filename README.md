# MyAgri Tomato AI

Local Flask app for tomato disease classification and a simple farmer-facing AI chat.

Setup

1. Create a Python virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Set environment variables:

```powershell
You can set environment variables in PowerShell or create a `.env` file. We provide `.env.example` as a template.

PowerShell (persistent):
```powershell
setx OPENROUTER_API_KEY "your_openrouter_api_key_here"
setx OPENROUTER_MODEL "depseek"  # or the model id you use
```

Or create a `.env` file from the example (recommended for local dev):

```powershell
copy .env.example .env
# then open .env and paste your API key
```
```

3. Run the app:

```powershell
cd app
python app.py
```

Health endpoints

- `GET /healthz` — basic liveness
- `GET /readyz` — checks model readiness

Notes

- Do not commit API keys to source.
- For production use a proper WSGI server (gunicorn) and containerize the app.
