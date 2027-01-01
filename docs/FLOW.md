# AIBOP - Luồng xử lý

```mermaid
flowchart TD
    A[Người dùng gửi nội dung hoặc tài liệu] --> B{AI phân loại được?}
    B -- Không --> M[Chuyển xử lý thủ công]
    B -- Có --> C[Đề xuất: Task / CRM / Document / Integrated]
    M --> D{Người có quyền duyệt}
    C --> D
    D -- Chỉnh sửa --> D
    D -- Từ chối --> X[Không tạo dữ liệu nghiệp vụ]
    D -- Xác nhận --> E{Backend kiểm tra}
    E -- Thiếu / sai dữ liệu --> D
    E -- Không đủ quyền --> Y[Chặn thao tác]
    E -- Trùng --> Z[Cảnh báo, không tạo mới]
    E -- Hợp lệ --> F[(Database)]
    F --> G[Dashboard và báo cáo]
```
