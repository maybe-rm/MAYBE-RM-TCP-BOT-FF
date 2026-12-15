# RAHAT TCP BOT — Railway Web Panel

## What is included
- Public email/password registration and login.
- SQLite user database (no separate database service).
- Per-user bot subprocess with Start / Stop controls.
- Live console stream and status dashboard.
- Passwords for website accounts are hashed.
- Game UID/password are passed to the child process at launch and are not written to SQLite or console logs.

## Deploy
1. Push this folder to a private GitHub repository.
2. Create a Railway project from the repository.
3. Add a Railway **Volume** to the service and mount it at `/data`. This keeps the SQLite file across redeploys.
4. Set these variables:
   - `DATA_DIR=/data`
   - `SECRET_KEY=` a long random secret
   - `COOKIE_SECURE=1`
   - `MAX_BOTS=2` (small private deployment; raise only if resources allow)
5. Deploy. Railway uses the `Procfile` / `railway.json` start command.

No Railway Postgres/MySQL service is required. SQLite is created automatically at `/data/rahat_tcp_users.sqlite3`.

## Important runtime notes
- Keep **one replica**. Process state and live logs are in memory and intentionally use one Gunicorn worker.
- Active game sessions are stopped if Railway restarts/redeploys the service. Users can launch again from the dashboard.
- Use a Railway Volume. Without it, SQLite may be lost when the container is replaced.
- Set a strong `SECRET_KEY`; otherwise login sessions reset on each restart.
- `MAX_BOTS` defaults to 3 and is capped at 10. For a small Railway instance, start with 2.
- This project does not retain game account passwords. Users must enter them again when launching after a restart.
- Use only game accounts you own and comply with the game's terms.
