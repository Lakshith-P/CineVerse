# CineVerse — Windows local run guide

> Local-development package. Nimbus deployment is intentionally excluded. Do not use the demo credentials on a public deployment.

## 1. Backend (PowerShell window 1)

```powershell
cd .\backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
# Generate a secret and replace SECRET_KEY in backend/.env:
python -c "import secrets; print(secrets.token_urlsafe(48))"
# Paste the generated value into SECRET_KEY in backend/.env.
# Add at least one provider key only if you want live LLM responses.
python seed_demo.py
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

If PowerShell blocks activation, use `Set-ExecutionPolicy -Scope Process RemoteSigned` only if permitted by your device policy, then activate again. Do not bypass Windows Application Control or disable endpoint security. If a Rollup `.node` file is blocked, ask your device administrator to approve the dependency or use an authorized development machine.

Check `http://127.0.0.1:8000/health` and API docs at `http://127.0.0.1:8000/docs`.

## 2. Frontend (PowerShell window 2, from project root)

```powershell
cd .\frontend
npm install
npm run dev
```

Open the URL Vite prints (normally `http://127.0.0.1:5173`). Keep both terminals running.

## 3. Local demo accounts

Run `python seed_demo.py` from the backend folder before login. It creates these accounts if absent:

| Role | Email | Password |
|---|---|---|
| Scriptwriter | `scriptwriter@cineverse.local` | `WriteFilm!2026` |
| Director | `director@cineverse.local` | `DirectFilm!2026` |
| Producer | `producer@cineverse.local` | `ProduceFilm!2026` |
| Admin | `admin@cineverse.local` | `AdminFilm!2026` |

The demo seeder does not reset an existing account's password. Passwords are hashed in the database. These credentials are for local evaluation only; replace them before sharing or deployment. Admin access is created by this local seeder; do not expose the seeder on a public server.

## 4. AI provider configuration

Provider keys belong only in `backend/.env`, never in frontend code. Supported integrations in this package: Groq, Gemini, OpenRouter and Ollama. Configure one or more keys to use hosted models. Ollama requires its local service and model to be installed. Free-tier access, model availability and quotas depend on provider account and can change.

The deterministic local parser is a fallback, not a generative model. Token counts are estimates; this build does not calculate verified provider billing or enforce a project-wide dollar budget. Do not interpret a missing cost as $0.

## 5. Known implementation limits — read before evaluation

This package is a working local-development foundation, not a verified completion of all CA4 requirements. In particular, independent second-model verification, strict nested JSON Schema validation, robust multi-stage orchestration, token-aware chunking, enforced financial budgets, full CRUD/update/delete, and the ten executable evaluation scenarios are not complete. The UI's role workspaces are differentiated at a basic level, not full production-grade role workflows. Automated frontend build and end-to-end tests must be run on your machine after `npm install`.

The assignment document specifies Nimbus deployment. This package excludes Nimbus as requested, so that original deployment criterion remains unmet.
