"""AIBOP MVP: tiếp nhận, phân loại, duyệt, theo dõi yêu cầu."""
import getpass, hashlib, hmac, html, os, secrets, sqlite3, sys, unicodedata
from contextlib import contextmanager
from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from ai import classify_ai

DB = os.getenv("AIBOP_DB", "aibop.db")
CATS = {"task": "Công việc", "crm": "Khách hàng", "document": "Tài liệu", "integrated": "Tổng hợp", "manual": "Cần phân loại"}
STATUS = {"pending": "Chờ duyệt", "approved": "Đã duyệt", "rejected": "Từ chối"}
KEYWORDS = {"task": ["cong viec", "giao viec", "nhac", "goi lai", "deadline", "han chot"],
            "crm": ["khach hang", "bao gia", "lien he", "tu van"],
            "document": ["hop dong", "tai lieu", "bien ban", "bao cao", "hoa don"]}
SCHEMA = """
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT UNIQUE, salt BLOB, pw BLOB, role TEXT);
CREATE TABLE IF NOT EXISTS requests(id INTEGER PRIMARY KEY, user_id INTEGER, content TEXT, norm TEXT,
 category TEXT, status TEXT DEFAULT 'pending', created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS activity_logs(id INTEGER PRIMARY KEY, user_id INTEGER, action TEXT,
 entity_id INTEGER, description TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE UNIQUE INDEX IF NOT EXISTS uniq_open ON requests(norm) WHERE status!='rejected';
"""

@contextmanager
def db():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; c.executescript(SCHEMA)
    try:
        with c: yield c
    finally: c.close()

def normalize(s):
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return " ".join("".join(ch for ch in s if unicodedata.category(ch) != "Mn").split())

def classify(text):
    """Phân loại theo từ khóa. Thay hàm này bằng lời gọi mô hình AI ở bước sau."""
    n = f" {normalize(text)} "
    hit = [c for c, words in KEYWORDS.items() if any(f" {w} " in n for w in words)]
    return hit[0] if len(hit) == 1 else "integrated" if hit else "manual"

def hash_pw(pw, salt): return hashlib.scrypt(pw.encode(), salt=salt, n=2**14, r=8, p=1)

def add_user(name, pw, role):
    if role not in ("staff", "manager") or len(pw) < 8:
        raise ValueError("role là staff/manager, mật khẩu từ 8 ký tự")
    salt = secrets.token_bytes(16)
    with db() as c:
        c.execute("INSERT INTO users(username,salt,pw,role) VALUES(?,?,?,?)", (name, salt, hash_pw(pw, salt), role))

def log(c, uid, action, rid, desc=""):
    c.execute("INSERT INTO activity_logs(user_id,action,entity_id,description) VALUES(?,?,?,?)", (uid, action, rid, desc))

app = FastAPI(docs_url=None, redoc_url=None)
app.add_middleware(SessionMiddleware, secret_key=os.getenv("AIBOP_SECRET") or secrets.token_hex(32),
                   same_site="strict", https_only=os.getenv("AIBOP_HTTPS") == "1", max_age=8 * 3600)

CSS = """*{box-sizing:border-box}:root{color-scheme:light dark;--bg:#f5f7fb;--card:#fff;--ink:#0f1f3d;--mute:#5b6b87;--line:#e1e7f0;--blue:#2563eb;--navy:#0b1933}
@media(prefers-color-scheme:dark){:root{--bg:#0a1020;--card:#121b31;--ink:#e8eefb;--mute:#97a6c4;--line:#25314d;--blue:#3b82f6;--navy:#060c1a}}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.5 Inter,'Segoe UI',sans-serif}
aside{position:fixed;inset:0 auto 0 0;width:232px;background:var(--navy);color:#fff;padding:24px 16px;display:flex;flex-direction:column;gap:4px}
aside a{color:#c3cee3;text-decoration:none;padding:9px 12px;border-radius:8px;display:flex;gap:10px;align-items:center}aside a:hover{background:#ffffff14;color:#fff}
.brand{font-size:20px;font-weight:700;padding:0 12px 20px}svg{width:17px;height:17px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8}
main{margin-left:232px;padding:0 32px 40px;max-width:1440px}header{display:flex;justify-content:space-between;align-items:center;padding:20px 0;border-bottom:1px solid var(--line);margin-bottom:24px;gap:16px}
h1{font-size:22px;margin:0}h2{font-size:15px;margin:0 0 12px}.muted{color:var(--mute)}.account{display:flex;gap:16px;align-items:center}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:20px}.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin-bottom:20px}
.stats .card{margin:0}.stats b{display:block;font-size:30px}
input,textarea,select,button{font:inherit;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:8px;padding:9px 12px}
textarea{width:100%;resize:vertical;margin-bottom:10px}button{cursor:pointer;font-weight:600}.primary{background:var(--blue);border-color:var(--blue);color:#fff}
.danger{color:#dc2626}:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--mute);font-size:12px}td.text{min-width:240px;white-space:pre-wrap;overflow-wrap:anywhere}td form{display:flex;gap:6px}
.badge{display:inline-block;white-space:nowrap;border-radius:99px;padding:2px 10px;font-size:12px;font-weight:600}
.pending{background:#f59e0b26;color:#b45309}.approved{background:#10b98126;color:#047857}.rejected{background:#ef444426;color:#dc2626}
.login{max-width:340px;margin:14vh auto;padding:0 16px}.login input,.login button{width:100%;margin-bottom:10px}
@media(max-width:800px){aside{position:static;width:auto}main{margin:0;padding:0 16px}.stats{grid-template-columns:1fr}}"""

def icon(d): return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
ICONS = {"send": icon("M22 2 11 13M22 2l-7 20-4-9-9-4z"), "stats": icon("M4 20V10M12 20V4M20 20v-7"), "list": icon("M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01")}

def page(body, code=200):
    return HTMLResponse(f'<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                        f'<title>AIBOP</title><style>{CSS}</style>{body}', code)

def box(inner, code=200): return page(f'<div class="login"><h1>AIBOP</h1><div class="card">{inner}</div></div>', code)

def me(req):
    uid = req.session.get("uid")
    with db() as c:
        u = c.execute("SELECT * FROM users WHERE id=?", (uid,)).fetchone()
    if not u: raise HTTPException(303, headers={"Location": "/login"})
    return u

def go(url="/"): return RedirectResponse(url, 303)

@app.get("/login")
def login_form():
    return box('<form method="post"><input name="username" placeholder="Tên đăng nhập" required> '
                '<input name="password" type="password" placeholder="Mật khẩu" required> <button class="primary">Đăng nhập</button></form>')

@app.post("/login")
def login(req: Request, username: str = Form(), password: str = Form()):
    with db() as c:
        u = c.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
    if not u or not hmac.compare_digest(u["pw"], hash_pw(password, u["salt"])):
        return box('<p>Sai tên đăng nhập hoặc mật khẩu. <a href="/login">Thử lại</a></p>', 401)
    req.session.clear(); req.session["uid"] = u["id"]
    return go()

@app.post("/logout")
def logout(req: Request):
    req.session.clear(); return go("/login")

@app.get("/")
def home(req: Request):
    u = me(req); boss = u["role"] == "manager"
    where, args = ("", ()) if boss else ("WHERE r.user_id=?", (u["id"],))
    with db() as c:
        rows = c.execute(f"SELECT r.*,u.username,strftime('%d/%m/%Y %H:%M',r.created_at,'+7 hours') AS local_time FROM requests r JOIN users u ON u.id=r.user_id {where} ORDER BY r.id DESC", args).fetchall()
    stats = "".join(f'<div class="card"><span class="badge {k}">{label}</span><b>{sum(r["status"] == k for r in rows)}</b></div>' for k, label in STATUS.items())
    trs = []
    for r in rows:
        act = ""
        if boss:
            act = "<td></td>"
            if r["status"] == "pending":
                opts = "".join(f'<option value="{k}"{" selected" if k == r["category"] else ""}>{v}</option>' for k, v in CATS.items())
                act = (f'<td><form method="post" action="/requests/{r["id"]}/review"><select name="category" aria-label="Loại">{opts}</select>'
                       '<button class="primary" name="decision" value="approved">Duyệt</button><button class="danger" name="decision" value="rejected">Từ chối</button></form></td>')
        trs.append(f'<tr><td>#{r["id"]}</td><td class="text">{html.escape(r["content"])}</td><td>{CATS[r["category"]]}</td><td>{html.escape(r["username"])}</td>'
                   f'<td class="muted" style="white-space:nowrap">{r["local_time"]}</td><td><span class="badge {r["status"]}">{STATUS[r["status"]]}</span></td>{act}</tr>')
    table = (f'<div class="scroll"><table><tr><th>Mã</th><th>Nội dung</th><th>Loại</th><th>Người gửi</th><th>Thời gian</th><th>Trạng thái</th>{"<th>Thao tác</th>" if boss else ""}</tr>{"".join(trs)}</table></div>'
             if rows else '<p class="muted">Chưa có yêu cầu nào. Nhập yêu cầu đầu tiên ở ô phía trên.</p>')
    nav = "".join(f'<a href="#{a}">{ICONS[a]}{t}</a>' for a, t in (("stats", "Thống kê"), ("send", "Gửi yêu cầu"), ("list", "Danh sách yêu cầu")))
    return page(f'<aside><div class="brand">AIBOP</div>{nav}</aside><main>'
                f'<header><div><h1>Trung tâm tiếp nhận yêu cầu</h1><span class="muted">Tiếp nhận và duyệt yêu cầu</span></div>'
                f'<div class="account"><span><b>{html.escape(u["username"])}</b><br><span class="muted">{"Quản lý" if boss else "Nhân viên"}</span></span>'
                '<form method="post" action="/logout"><button>Đăng xuất</button></form></div></header>'
                f'<section class="stats" id="stats">{stats}</section>'
                '<form method="post" action="/requests" class="card" id="send"><h2>Gửi yêu cầu</h2><textarea name="content" rows="3" maxlength="5000" placeholder="Bạn cần xử lý việc gì?" required></textarea>'
                f'<button class="primary">Gửi yêu cầu</button></form><section class="card" id="list"><h2>Danh sách yêu cầu</h2>{table}</section></main>')

@app.post("/requests")
def create(req: Request, content: str = Form(max_length=5000)):
    u = me(req); text = content.strip()
    if not text: return box('<p>Nội dung đang trống. <a href="/">Nhập lại</a></p>', 400)
    try:
        with db() as c:
            rid = c.execute("INSERT INTO requests(user_id,content,norm,category) VALUES(?,?,?,?)",
                            (u["id"], text, normalize(text), classify_ai(text, classify))).lastrowid
            log(c, u["id"], "create", rid)
    except sqlite3.IntegrityError:
        return box('<p>Yêu cầu này đã có, không tạo thêm. <a href="/">Quay lại</a></p>', 409)
    return go()

@app.post("/requests/{rid}/review")
def review(req: Request, rid: int, decision: str = Form(), category: str = Form()):
    u = me(req)
    if u["role"] != "manager": raise HTTPException(403, "Chỉ quản lý được duyệt")
    if decision not in ("approved", "rejected") or category not in CATS: raise HTTPException(400)
    if decision == "approved" and category == "manual":
        return box('<p>Hãy chọn loại trước khi duyệt. <a href="/">Quay lại</a></p>', 400)
    with db() as c:
        n = c.execute("UPDATE requests SET status=?,category=? WHERE id=? AND status='pending'", (decision, category, rid)).rowcount
        if not n: raise HTTPException(409, "Yêu cầu đã được xử lý")
        log(c, u["id"], decision, rid, category)
    return go()

if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "adduser":
        add_user(sys.argv[2], getpass.getpass("Mật khẩu (từ 8 ký tự): "), sys.argv[3]); print("Đã tạo tài khoản")
    else: print("Dùng: python app.py adduser <tên> <staff|manager>")
