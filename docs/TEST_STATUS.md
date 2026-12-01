# Verification performed while packaging

- Python source compilation (`python -m compileall -q app seed_demo.py`): PASS.
- ZIP extraction and source inventory: PASS.
- Frontend production build: NOT RUN. `node_modules` was not present; dependency installation timed out in this environment.
- Backend API integration tests: NOT RUN. Required runtime packages `passlib` and `python-jose` were not installed in this environment.
- Demo account creation and login against a running API: NOT RUN.
- Live calls to Groq/Gemini/OpenRouter/Ollama: NOT RUN; no user provider credentials were supplied.
- Ten CA4 evaluation tasks: NOT RUN; not implemented as executable tests in this package.

This record is intentionally explicit. Run the Windows setup guide and perform the smoke tests before submitting. Do not describe unrun tests as passing.
