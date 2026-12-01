# Verification status for this ZIP

## Verified in the packaging environment
- Backend Python source compiles with `python -m compileall -q backend/app backend/seed_demo.py`.
- Deterministic parser smoke test passes: recognizes five Markdown-numbered INT/EXT scene headings and the three speaking characters in the supplied sample; excludes title and FADE OUT/THE END markers.
- ZIP archive integrity checked after packaging.

## Not verified; do not claim these pass
- Full frontend TypeScript/Vite production build. `npm install` timed out in the packaging environment.
- Full FastAPI integration test with a running SQLite database and seeded users. `passlib` and `python-jose` were not installed in the packaging environment.
- Live Groq, Gemini, OpenRouter or Ollama calls. Provider keys and local Ollama service are user/account dependent. A fallback parser is not an LLM.
- Browser end-to-end tests for every role and every control.
- The ten CA4 evaluation scenarios and all 15 CA4 phases.
- Nimbus deployment. This local-only package intentionally excludes Nimbus at the user's request; the original assignment requirement remains unmet.

## Important behaviour changes in this revision
- Login/registration accept local demo email domains such as `.local`.
- Saving a draft has a dedicated endpoint; screenplay text is also persisted when the project owner runs analysis.
- Project-specific analysis history can be retrieved after refresh.
- Director/producer accounts can view project workspaces and their saved analyses; screenplay edits remain owner/admin-only.
- Provider errors redact Gemini key query parameters before returning errors.
- Local parser handles Markdown scene headings and avoids treating screenplay endings as characters.

A successful compile or parser smoke test is not proof that the entire application is error-free. Run the steps in `START_HERE_WINDOWS.md` and complete the acceptance checklist before submission.
