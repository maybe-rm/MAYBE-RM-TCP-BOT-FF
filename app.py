import os, re, time, sqlite3, secrets, threading, subprocess, sys, queue, signal
from functools import wraps
from pathlib import Path
from flask import Flask, request, session, redirect, url_for, render_template, jsonify, Response, flash
from werkzeug.security import generate_password_hash, check_password_hash

ROOT = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get("DATA_DIR", ROOT / "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "rahat_tcp_users.sqlite3"
SECRET = os.environ.get("SECRET_KEY")
if not SECRET:
    SECRET = secrets.token_hex(32)
    print("WARNING: SECRET_KEY not set; sessions will reset after restart. Set SECRET_KEY in Railway.")
app = Flask(__name__)
app.secret_key = SECRET
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
                  SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE", "1") == "1",
                  MAX_CONTENT_LENGTH=16 * 1024)

MAX_BOTS = max(1, min(int(os.environ.get("MAX_BOTS", "3")), 10))
processes = {}
logs = {}
lock = threading.RLock()

def db():
    con = sqlite3.connect(DB_PATH, timeout=15)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")
init_db()

def csrf_token():
    if "_csrf" not in session:
        session["_csrf"] = secrets.token_urlsafe(24)
    return session["_csrf"]
app.jinja_env.globals["csrf_token"] = csrf_token

def csrf_check():
    return secrets.compare_digest(session.get("_csrf", ""), request.form.get("_csrf", "") or request.headers.get("X-CSRF-Token", ""))

def login_required(fn):
    @wraps(fn)
    def wrapped(*a, **kw):
        if not session.get("user_id"):
            return redirect(url_for("login"))
        return fn(*a, **kw)
    return wrapped

def push_log(uid, line):
    with lock:
        q = logs.setdefault(uid, [])
        q.append({"time": time.strftime("%H:%M:%S"), "line": line.rstrip()[:1200]})
        del q[:-250]

def read_output(uid, proc):
    try:
        for line in iter(proc.stdout.readline, ""):
            push_log(uid, line)
    finally:
        push_log(uid, "[system] Bot process ended.")

def get_user_bot(uid):
    with lock:
        p = processes.get(uid)
        if p and p.poll() is not None:
            processes.pop(uid, None)
            return None
        return p

@app.get("/")
def home():
    if session.get("user_id"):
        return redirect(url_for("dashboard"))
    return render_template("landing.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        if not csrf_check(): return "Invalid request", 400
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) or len(email) > 190:
            flash("Enter a valid email address.", "error")
        elif len(password) < 8 or len(password) > 128:
            flash("Password must be 8–128 characters.", "error")
        else:
            try:
                with db() as con:
                    cur = con.execute("INSERT INTO users(email,password_hash) VALUES(?,?)",
                                      (email, generate_password_hash(password)))
                    session.clear()
                    session["user_id"] = cur.lastrowid
                    session["email"] = email
                    return redirect(url_for("dashboard"))
            except sqlite3.IntegrityError:
                flash("This email is already registered.", "error")
    return render_template("auth.html", mode="signup")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if not csrf_check(): return "Invalid request", 400
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with db() as con:
            user = con.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["email"] = user["email"]
            return redirect(url_for("dashboard"))
        flash("Email or password is incorrect.", "error")
    return render_template("auth.html", mode="login")

@app.post("/logout")
@login_required
def logout():
    if not csrf_check(): return "Invalid request", 400
    session.clear()
    return redirect(url_for("home"))

@app.get("/dashboard")
@login_required
def dashboard():
    uid = str(session["user_id"])
    p = get_user_bot(uid)
    with db() as con:
        total = con.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    with lock:
        active = sum(1 for x in processes.values() if x.poll() is None)
        recent = list(logs.get(uid, []))[-40:]
    return render_template("dashboard.html", running=bool(p), active=active,
                           total=total, max_bots=MAX_BOTS, recent=recent)

@app.post("/bot/start")
@login_required
def bot_start():
    if not csrf_check(): return jsonify(ok=False, error="Invalid request"), 400
    uid = str(session["user_id"])
    game_uid = request.form.get("game_uid", "").strip()
    game_password = request.form.get("game_password", "")
    region = request.form.get("region", "BD").upper()
    if not game_uid.isdigit() or len(game_uid) > 24 or not game_password or len(game_password) > 256:
        return jsonify(ok=False, error="Valid Game UID and password are required."), 400
    if region not in {"BD","IND","PK","SG","ID","ME","VN","TW","CIS","TH","EU","US","SAC","LK","BR"}:
        return jsonify(ok=False, error="Unsupported region."), 400
    with lock:
        old = processes.get(uid)
        if old and old.poll() is None:
            return jsonify(ok=False, error="Your bot is already running."), 409
        active = sum(1 for p in processes.values() if p.poll() is None)
        if active >= MAX_BOTS:
            return jsonify(ok=False, error=f"Server capacity reached ({MAX_BOTS} bots)."), 429
        env = os.environ.copy()
        env.update({"RAHAT_BOT_UID": game_uid, "RAHAT_BOT_PASSWORD": game_password, "RAHAT_REGION": region})
        # Credentials are passed only to the child process environment, never written to SQLite or logs.
        try:
            proc = subprocess.Popen([sys.executable, str(ROOT / "main.py")], cwd=str(ROOT),
                env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, bufsize=1, start_new_session=True)
        except Exception as exc:
            return jsonify(ok=False, error=f"Could not start bot: {exc}"), 500
        processes[uid] = proc
        logs[uid] = []
        threading.Thread(target=read_output, args=(uid, proc), daemon=True).start()
    push_log(uid, f"[system] Bot process started for Game UID {game_uid} ({region}).")
    return jsonify(ok=True, message="Bot started. Watch the live console for login status.")

@app.post("/bot/stop")
@login_required
def bot_stop():
    if not csrf_check(): return jsonify(ok=False, error="Invalid request"), 400
    uid = str(session["user_id"])
    with lock:
        proc = processes.get(uid)
        if not proc or proc.poll() is not None:
            processes.pop(uid, None)
            return jsonify(ok=False, error="No running bot found."), 404
        try:
            os.killpg(proc.pid, signal.SIGTERM)
        except Exception:
            proc.terminate()
    push_log(uid, "[system] Stop requested.")
    return jsonify(ok=True, message="Stop signal sent.")

@app.get("/api/status")
@login_required
def api_status():
    uid = str(session["user_id"])
    p = get_user_bot(uid)
    with lock:
        active = sum(1 for x in processes.values() if x.poll() is None)
        recent = list(logs.get(uid, []))[-100:]
    return jsonify(running=bool(p), active=active, max_bots=MAX_BOTS, logs=recent)

@app.get("/api/stream")
@login_required
def api_stream():
    uid = str(session["user_id"])
    def generate():
        last = 0
        while True:
            with lock:
                entries = logs.get(uid, [])
                batch = entries[last:]
                last = len(entries)
                p = processes.get(uid)
                running = bool(p and p.poll() is None)
            for item in batch:
                import json
                yield "data: " + json.dumps(item, ensure_ascii=False) + "\n\n"
            yield "event: status\ndata: " + ("running" if running else "stopped") + "\n\n"
            time.sleep(1.2)
    return Response(generate(), mimetype="text/event-stream",
                    headers={"Cache-Control":"no-cache", "X-Accel-Buffering":"no"})

@app.get("/health")
def health():
    return {"status":"ok","service":"RAHAT TCP BOT"}

@app.errorhandler(413)
def too_large(_):
    return "Request too large", 413

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    app.run(host="0.0.0.0", port=port, threaded=True)
