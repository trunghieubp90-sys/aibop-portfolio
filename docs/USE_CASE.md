# AIBOP - Unified Request Center

## 1. Mục tiêu
Tiếp nhận mọi yêu cầu tại một nơi. AI phân tích và đề xuất, con người duyệt trước khi lưu.

## 2. Vai trò
| Vai trò | Nhiệm vụ |
|---|---|
| Người gửi | Nhập nội dung hoặc tải tài liệu |
| AI | Phân tích, phân loại, đề xuất xử lý |
| Người có quyền duyệt | Xác nhận, chỉnh sửa hoặc từ chối |
| Backend | Kiểm tra quyền, dữ liệu, chống trùng và lưu |

## 3. Phân loại yêu cầu
- **Task:** công việc cần thực hiện
- **CRM:** thông tin khách hàng
- **Document:** tài liệu cần xử lý
- **Integrated:** yêu cầu liên quan nhiều nhóm trên

## 4. Luồng chính
1. Người dùng gửi yêu cầu.
2. AI phân tích và phân loại.
3. Người có quyền kiểm tra đề xuất.
4. Backend xác thực quyền, kiểm tra dữ liệu và trùng lặp.
5. Lưu vào database.
6. Dashboard lấy số liệu từ database để theo dõi, báo cáo.

## 5. Ngoại lệ
- Đề xuất bị từ chối: không tạo dữ liệu nghiệp vụ.
- Thiếu hoặc sai dữ liệu: yêu cầu bổ sung.
- Không đủ quyền: chặn thao tác.
- Phát hiện trùng: cảnh báo, không tạo bản ghi mới.
- AI lỗi hoặc không phân loại được: chuyển xử lý thủ công.

## 6. Nguyên tắc
AI chỉ đề xuất, không tự ghi dữ liệu khi chưa được duyệt.

## 7. Trạng thái
Giai đoạn thiết kế.
