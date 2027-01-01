import os, tempfile
os.environ["AIBOP_DB"] = os.path.join(tempfile.mkdtemp(), "t.db")
from fastapi.testclient import TestClient
import app as m

def client(name):
    c = TestClient(m.app)
    c.post("/login", data={"username": name, "password": "matkhau-test"})
    return c

def test_flow():
    m.add_user("nv", "matkhau-test", "staff"); m.add_user("ql", "matkhau-test", "manager")
    s, b = client("nv"), client("ql")
    assert s.post("/requests", data={"content": "Gọi lại cho khách hàng A <script>"}).status_code == 200
    assert "<script>" not in s.get("/").text
    assert s.post("/requests", data={"content": "gọi lại cho  khách hàng a <script>"}).status_code == 409
    ok = {"decision": "approved", "category": "crm"}
    assert s.post("/requests/1/review", data=ok).status_code == 403
    assert b.post("/requests/1/review", data=ok).status_code == 200
    assert b.post("/requests/1/review", data=ok).status_code == 409
    assert "Đăng nhập" in TestClient(m.app).get("/").text

def test_classify():
    assert m.classify("Soạn hợp đồng") == "document"
    assert m.classify("abc") == "manual"
    assert m.classify("Gửi báo giá và hợp đồng") == "integrated"
