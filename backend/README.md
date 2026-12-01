# CineVerse backend

## Windows PowerShell setup
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env and add provider keys (never put keys in frontend)
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs

Create the first admin once via POST `/api/admin/bootstrap` using your own email and a strong password. Then login. Public registration only allows scriptwriter/director/producer. SQLite database is created automatically.
