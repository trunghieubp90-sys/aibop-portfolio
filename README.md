# AIBOP – Unified Request Center (MVP)

**English** | [Tiếng Việt](#tiếng-việt)

## Background

AIBOP – Unified Request Center is an internal request management application designed to centralize the process of submitting, classifying, reviewing, and handling requests within an organization.

Employees submit requests through one platform. AI assists with request classification, while managers review each request and decide whether to approve or reject it.

## Related Projects

- [Multi-Agent CRM Automation](https://github.com/trunghieubp90-sys/multi-agent-crm-automation)
- [n8n Automation Portfolio](https://github.com/trunghieubp90-sys/n8n-automation-portfolio)

## Screenshots

### Manager View

![Manager view](docs/screenshot.png)

### Staff View

![Staff view](docs/screenshot_staff.png)

## Key Features

- **Role-based access:** Two user roles – Staff and Manager.
- **Request submission:** Employees can submit internal requests through the application.
- **AI-powered classification:** Uses Gemini API to assist with request classification.
- **Keyword fallback:** Provides a fallback classification mechanism when AI is unavailable.
- **Duplicate request prevention:** Blocks duplicate requests to reduce redundant submissions.
- **Approval workflow:** Managers can review, approve, or reject submitted requests.
- **Statistics:** Provides an overview of request statuses and processing activities.
- **Activity log:** Records system activities for operational tracking.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | SQLite |
| AI Integration | Google Gemini API |
| Testing | pytest |
| Server | Uvicorn |

## Run on Windows

### 1. Clone the repository

```powershell
git clone https://github.com/trunghieubp90-sys/AIBOP.git
cd AIBOP
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Install dependencies

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

### 4. Create user accounts

Create a manager account:

```powershell
.venv\Scripts\python app.py adduser quanly manager
```

Create a staff account:

```powershell
.venv\Scripts\python app.py adduser nhanvien staff
```

### 5. Configure Gemini API

Set your Gemini API key:

```powershell
$env:GEMINI_API_KEY="your_key"
```

Replace `your_key` with your own API key.

**Security note:** Never publish your actual API key, passwords, or other sensitive credentials in the repository.

### 6. Start the application

```powershell
.venv\Scripts\python -m uvicorn app:app
```

Open the application:

http://127.0.0.1:8000

## Project Documentation

The following documents describe the business requirements, workflows, data structure, and testing:

- [Use Case](docs/USE_CASE.md)
- [Process Flow](docs/FLOW.md)
- [Data Model](docs/DATA_MODEL.md)
- [Test Report](docs/TEST_REPORT.md)

## Current Limitations

This project is currently an MVP prototype designed to run in a local development environment.

The following capabilities have not yet been implemented for production deployment:

- HTTPS and production-grade security configuration.
- Multi-company data isolation.
- Automated database backup and recovery.
- Production deployment and infrastructure configuration.

## Development Approach

This project was developed with AI assistance, combining business process analysis, backend development, AI integration, and software testing.

The implementation focuses on demonstrating how AI can support internal business operations through a structured request management and approval workflow.

---

# Tiếng Việt

## Tổng quan dự án

**AIBOP – Unified Request Center** là ứng dụng quản lý và xử lý yêu cầu nội bộ doanh nghiệp.

Hệ thống tập trung quy trình tiếp nhận yêu cầu tại một nơi: nhân viên gửi yêu cầu, AI hỗ trợ phân loại nội dung, quản lý xem xét và quyết định phê duyệt hoặc từ chối.

Mục tiêu là hỗ trợ doanh nghiệp chuẩn hóa quy trình xử lý yêu cầu, hạn chế thao tác thủ công và tăng khả năng theo dõi hoạt động nội bộ.

## Chức năng chính

- **Phân quyền người dùng:** Hai vai trò nhân viên (Staff) và quản lý (Manager).
- **Tiếp nhận yêu cầu:** Nhân viên gửi yêu cầu thông qua hệ thống.
- **AI phân loại:** Tích hợp Gemini API để hỗ trợ phân loại nội dung yêu cầu.
- **Phân loại dự phòng:** Sử dụng cơ chế từ khóa khi AI không khả dụng.
- **Chặn yêu cầu trùng:** Hạn chế việc gửi các yêu cầu trùng lặp.
- **Quy trình phê duyệt:** Quản lý có thể xem xét, phê duyệt hoặc từ chối yêu cầu.
- **Thống kê:** Theo dõi tình trạng và kết quả xử lý yêu cầu.
- **Nhật ký hoạt động:** Ghi nhận hoạt động hệ thống phục vụ theo dõi vận hành.

## Công nghệ sử dụng

- Python
- FastAPI
- SQLite
- Google Gemini API
- pytest
- Uvicorn

## Cài đặt và chạy ứng dụng

Xem hướng dẫn chi tiết tại mục [Run on Windows](#run-on-windows) phía trên.

## Tài liệu dự án

- [Use Case](docs/USE_CASE.md)
- [Process Flow](docs/FLOW.md)
- [Data Model](docs/DATA_MODEL.md)
- [Test Report](docs/TEST_REPORT.md)

## Trạng thái dự án

AIBOP hiện là MVP đang hoạt động trong môi trường máy cá nhân.

Dự án được xây dựng với sự hỗ trợ của AI, tập trung vào việc kết hợp phân tích nghiệp vụ, xây dựng backend, tích hợp AI và kiểm thử phần mềm.

Các bước phát triển tiếp theo hướng đến việc tăng cường bảo mật, hoàn thiện kiểm thử và chuẩn bị khả năng triển khai trong môi trường doanh nghiệp.

---

**Project:** AIBOP – Unified Request Center  
**Status:** MVP – Local Prototype  
**Development:** Built with AI assistance
