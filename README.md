# CineVerse — local full-stack CA4 development package

CineVerse is a React/Vite + FastAPI + SQLite local-development foundation for screenplay intelligence and film-production planning. It includes role-based authentication (scriptwriter, director, producer, admin), project creation/list/read, PDF/DOCX/TXT screenplay upload, four provider adapters (Groq, Gemini, OpenRouter, Ollama), automatic/manual/compare modes, a deterministic local parsing fallback, basic JSON required-key checks, estimated tokens, and audit events.

## Important status notice

This package is **not a verified completion of all 15 CA4 phases**. See `docs/PHASE_STATUS.md` and `docs/TEST_STATUS.md` for the exact status and test evidence. The package excludes Nimbus deployment as requested; the CA4 brief's Nimbus deployment criterion therefore remains unmet.

## Run locally on Windows

Follow `START_HERE_WINDOWS.md` exactly. Run the backend and frontend in separate PowerShell terminals. The demo accounts are local-only and listed there.

## Current limitations that matter for assessment

- Model comparison is not independent multi-model verification.
- Structured response checking verifies required top-level keys, not a complete nested JSON Schema.
- There is no complete multi-stage orchestration/decomposition pipeline.
- Token values are estimates; provider-reported token usage and actual cost are not reliably captured.
- `AI_BUDGET_USD` is not an enforced project-wide financial budget.
- Long inputs above the hard character limit are rejected rather than chunked and summarized.
- Project CRUD is incomplete (create/list/read are present; full update/delete workflows are not).
- The ten mandatory CA4 scenarios are not implemented as a complete executable evaluation suite with captured evidence.
- Role workspaces are differentiated at a basic level, not complete production-grade workflows.

## Provider credentials

Keep API keys only in `backend/.env`. Provider free tiers, quotas and model availability vary. Ollama requires a locally installed model and running service. The deterministic parser is not an LLM and must be labelled as a local fallback.

## Verification

Python source compilation and ZIP integrity were checked during packaging. Frontend dependency installation/build, backend live API integration, demo login, live provider calls, and the ten CA4 tests were not verified in this environment. See `docs/TEST_STATUS.md`.

## Latest verification notes
See `docs/VERIFICATION_STATUS.md` for exactly what was tested and what remains unverified. Run `python tests/smoke_parser.py` from the project root to test the local screenplay parser.
