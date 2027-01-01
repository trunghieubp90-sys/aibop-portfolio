# AIBOP - Mô hình dữ liệu (bản nháp)

## Bảng requests
| Cột | Ý nghĩa |
|---|---|
| request_id | Mã riêng, ví dụ REQ-0001 |
| created_by | Người gửi |
| content | Nội dung yêu cầu |
| file_url | Tài liệu đính kèm (nếu có) |
| category | task / crm / document / integrated |
| status | Trạng thái hiện tại |
| reviewed_by | Người duyệt |
| created_at | Thời điểm tạo |
| reviewed_at | Thời điểm duyệt |

## Giá trị của status
- NEW: mới gửi
- PENDING_REVIEW: chờ duyệt
- MANUAL: cần xử lý thủ công
- APPROVED: đã xác nhận và lưu
- REJECTED: bị từ chối

## Bảng audit_logs
| Cột | Ý nghĩa |
|---|---|
| log_id | Mã nhật ký |
| request_id | Yêu cầu liên quan |
| actor | Ai thực hiện |
| action | create / edit / approve / reject |
| created_at | Thời điểm |
