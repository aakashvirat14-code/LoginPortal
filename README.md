# Login Portal

A small Python Flask app for deployment practice. No database required.

Demo login: `admin` / `Admin@123`.

## Run locally (Windows PowerShell)

Requires Python 3.10 or newer. Open a terminal in the extracted LoginPortal folder.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000.

## Deployment entry point

WSGI application: `app:app`. A production WSGI server (Waitress) is included in requirements.txt, and can run on Windows or Linux. For a local production-server check, after installing requirements run:

```powershell
.\.venv\Scripts\waitress-serve.exe --listen=127.0.0.1:8000 app:app
```

Open http://127.0.0.1:8000. The target host may need a different address/port and a reverse proxy or other hosting configuration.

Optional environment variables: `DEMO_USERNAME`, `DEMO_PASSWORD`, `SECRET_KEY`, `COOKIE_SECURE` (set to `1` when serving through HTTPS). `PORT` controls the development server only. Set a strong, stable secret key (for example, generate with `python -c "import secrets; print(secrets.token_hex(32))"`) before deployment; otherwise restarting the app invalidates existing sessions.

This is a practice-only login, not a production authentication system. Do not use real passwords or expose the default demo credentials publicly. It has no database, account registration, or rate limiting. For public deployments, use unique credentials, a secret key, HTTPS, and appropriate authentication protections.
