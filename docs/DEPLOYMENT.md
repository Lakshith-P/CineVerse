# Deployment — ByteXL Nimbus

The CA4 brief explicitly requires development and deployment on ByteXL Nimbus. Local development is for implementation and testing; local success is not a substitute for the Nimbus deployment.

1. Create frontend and backend services in the Nimbus environment according to its supported runtime workflow.
2. Deploy `frontend/` as the web frontend; set its API base/proxy to the deployed backend URL (update `frontend/vite.config.ts` only for local proxy; configure production API URL via a Vite environment variable before deployment).
3. Deploy `backend/` with `uvicorn app.main:app --host 0.0.0.0 --port $PORT` (adapt to Nimbus start-command requirements).
4. Configure persistent PostgreSQL or the platform's persistent database. SQLite on ephemeral storage is not suitable for production persistence.
5. Add provider API keys as backend-only Nimbus secrets. Never place keys in frontend environment variables.
6. Set `FRONTEND_ORIGINS` to the exact deployed frontend origin and set a strong `SECRET_KEY`.
7. Bootstrap the admin once through `/api/admin/bootstrap`; then disable/restrict bootstrap if the platform supports it.
8. Verify `/health`, auth, project CRUD, upload, AI provider, database persistence and all evaluation cases on the deployed app.
9. Record the deployed frontend URL and screenshots in the report.
