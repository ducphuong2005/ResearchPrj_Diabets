# Kế hoạch triển khai bài báo sàng lọc đái tháo đường

**Quyết định nghiên cứu.** Đo giá trị bổ sung của bảng hỏi lối sống khi đã có thông tin khám cơ bản. Ưu tiên số ca có HbA1c ở ngưỡng đái tháo đường được phát hiện với cùng ngân sách xét nghiệm. Dùng NHANES cho câu hỏi chính và hai CSV hiện có cho thực nghiệm tái lập theo nguồn.

| Tài liệu | Khi nào dùng |
|---|---|
| [Đề cương và yêu cầu nghiệm thu](nghien-cuu.md) | Chốt quần thể, biến, nhãn, cách so sánh, hình bảng và giới hạn của bài. |
| [Backlog và phân công](backlog.md) | Tra người chịu trách nhiệm, hạn, phụ thuộc và bằng chứng cần bàn giao cho từng task. |
| [Kiểm thử và tái lập](kiem-thu.md) | Xác định điều kiện cho phép chạy test cuối, đưa mô hình lên Flask và nộp bài. |
| [Quy trình Git, push và PR](quy-trinh-git.md) | Đặt tên nhánh, kiểm tra dữ liệu trước push, phân reviewer và duyệt merge. |

## Các mốc bàn giao

| Hạn dự kiến | Kết quả để chuyển giai đoạn | Người chốt |
|---|---|---|
| 18/12/2026 | Có protocol và đánh giá khả thi về chu kỳ, biến, nhãn và số ca. | Phương |
| 15/01/2027 | Chốt cohort, từ điển biến, manifest chia tập và bộ kiểm tra dữ liệu. | Phương + Kỳ |
| 19/02/2027 | Hoàn tất bốn cấu hình chính trên tập phát triển và bảng đối chứng CSV. | Phương |
| 15/03/2027 | Khóa cấu hình, chạy đánh giá giữ ngoài, lưu bảng và hình có mã lần chạy. | Phương + Thuỷ |
| 31/03/2027 | Demo dùng cùng pipeline với thí nghiệm, có báo cáo kiểm thử. | Thuỷ nghiệm thu |
| 30/04/2027 | Bản thảo, phụ lục tái lập, báo cáo và slide sẵn sàng bàn giao. | Phương |

Lịch bắt đầu từ 08/12/2026, bám các mốc trong thuyết minh. NHANES là nguồn cần bổ sung. Việc chọn chu kỳ và cỡ mẫu là đầu ra giai đoạn đầu. Bảng backlog ghi công việc dự kiến, chưa có kết quả mô hình mới.
