# AIBOP - Unified Request Center (MVP)

**English** | [Tiếng Việt](#tiếng-việt)

Staff submit internal requests, AI classifies them, a manager approves.

![Manager view](docs/screenshot.png)

![Staff view](docs/screenshot_staff.png)

## Features
Two user roles, duplicate blocking, Gemini classification (keyword fallback),
approve or reject, statistics, activity log.

## Tech stack
Python, FastAPI, SQLite, Gemini API, pytest

## Run on Windows
```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py adduser quanly manager
.venv\Scripts\python app.py adduser nhanvien staff
$env:GEMINI_API_KEY="your_key"
.venv\Scripts\python -m uvicorn app:app
```
Open http://127.0.0.1:8000

## Documents (in Vietnamese)
- [Use case](docs/USE_CASE.md)
- [Process flow](docs/FLOW.md)
- [Data model](docs/DATA_MODEL.md)
- [Test report](docs/TEST_REPORT.md)

## Limitations
Local prototype: no HTTPS, multi-company data separation or automatic backup.
Built with AI assistance.

## Tiếng Việt
Ứng dụng tiếp nhận yêu cầu nội bộ: nhân viên gửi, AI phân loại, quản lý duyệt.
Có 2 vai trò, chặn trùng, thống kê và nhật ký. Đây là bản thử chạy trên máy
cá nhân, phát triển với sự hỗ trợ của AI. Cách chạy xem ở mục "Run on Windows".
