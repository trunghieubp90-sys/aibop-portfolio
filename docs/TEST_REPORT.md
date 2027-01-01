# AIBOP - Báo cáo kiểm thử

- Ngày: 31/12/2026
- Môi trường: Windows, chạy trên máy cá nhân, dữ liệu thử

## Kiểm thử thủ công
| # | Trường hợp | Kết quả mong đợi | Kết quả |
|---|---|---|---|
| 1 | Gửi yêu cầu | Tạo yêu cầu chờ duyệt | Đạt |
| 2 | Quản lý duyệt | Trạng thái Đã duyệt | Đạt |
| 3 | Quản lý từ chối | Trạng thái Từ chối | Đạt |
| 4 | Gửi trùng | Báo đã có, không tạo thêm | Đạt |
| 5 | Gemini phân loại "Xin duyệt mua 1 máy in..." | Công việc | Đạt |

## Kiểm thử tự động (pytest)
Phân quyền duyệt, chặn trùng, không duyệt hai lần, yêu cầu đăng nhập,
không chèn được thẻ script, phân loại theo từ khóa.

Kết quả: 2 passed, 1 warning in 1.31s (cảnh báo deprecation của httpx trong TestClient, không ảnh hưởng chức năng).

## Lỗi đã gặp và cách xử lý
| Lỗi | Xử lý |
|---|---|
| Giờ hiển thị theo UTC | Đổi sang UTC+7 khi hiển thị |
| Gemini trả HTTP 400 | Đặt lại API key |

## Chưa kiểm thử
Nhiều người dùng cùng lúc, độ chính xác AI trên tập mẫu lớn,
sao lưu và khôi phục, bảo mật chuyên sâu.
