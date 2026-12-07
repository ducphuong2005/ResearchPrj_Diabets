# Backlog triển khai

Phương phụ trách thiết kế nghiên cứu, mô hình, quyết định kỹ thuật và bản thảo cuối. Kỳ phụ trách nguồn dữ liệu, cohort, đối chứng và phân tích mô tả. Thuỷ phụ trách kiểm thử, đồng thời tự thực hiện một phần nghiên cứu gồm rà mã bảng hỏi và viết kết quả kiểm tra độ thiếu.

Điểm là ước lượng khối lượng tương đối, gồm cả nghiệm thu đầu ra. Tổng 100 điểm, Phương 50, Kỳ 32, Thuỷ 18. Mỗi dòng có một người chịu trách nhiệm chính. Hạn tháng 12 thuộc năm 2026, các hạn tháng 01–04 thuộc năm 2027.

| ID | Hạn | Chủ trì | Điểm | Phụ thuộc | Công việc và điều kiện đóng |
|---|---|---|---:|---|---|
| P01 | 14/12 | Phương | 4 | — | Soạn protocol v1, ghi điều kiện chọn mẫu, định nghĩa nhãn, ngân sách xét nghiệm, phép so sánh chính và cách xử lý điểm hòa. Kỳ rà khả năng lấy biến. |
| K01 | 18/12 | Kỳ | 5 | P01 | Lập manifest NHANES và ma trận biến × chu kỳ, thống kê số người và số ca đủ điều kiện theo chu kỳ ứng viên. Đề xuất chu kỳ test và ghi lý do. |
| T01 | 18/12 | Thuỷ | 2 | P01 | Đối chiếu câu hỏi hút thuốc và vận động ở hai chu kỳ ứng viên cùng Kỳ. Bàn giao bảng mã gốc, mã thiếu, đơn vị và ví dụ quy đổi trên dữ liệu giả. |
| K02 | 08/01 | Kỳ | 7 | K01, T01 | Viết script tạo cohort và hai tập biến A/B. Xuất sơ đồ số lượng qua từng bước lọc, tỷ lệ thiếu và bảng so khớp số người trước/sau nối. |
| T02 | 12/01 | Thuỷ | 3 | K02 | Tạo fixture giả và kiểm tra tự động khóa người, bảng có nhiều lần đo, mã thiếu, nhãn biên. Viết đoạn mô tả biến thiếu nhiều nhất từ bảng tổng hợp. |
| P02 | 15/01 | Phương | 5 | K02, T02 | Duyệt cohort, khóa danh sách đặc trưng, chu kỳ test, fold và protocol phân tích. Bàn giao cấu hình cùng checksum của manifest nội bộ. |
| K03 | 29/01 | Kỳ | 5 | P01 | Đối soát 768 + 465 dòng với tệp gộp, kiểm tra trùng, nhãn và đơn vị theo nguồn. Xuất bảng ánh xạ và lý do giữ/bỏ từng biến. |
| P03 | 05/02 | Phương | 8 | P02 | Xây pipeline dùng chung và chạy Logistic cho A, A+B. Bàn giao dự đoán ngoài fold cục bộ, cấu hình, kết quả tổng hợp và lệnh tái lập. |
| K04 | 15/02 | Kỳ | 6 | K03 | Chạy đối chứng logistic và BiLSTM trên CSV, kiểm tra chuyển nguồn hai chiều trên biến tương thích. Ghi seed, số mẫu và chỉ số mỗi chiều. |
| P04 | 19/02 | Phương | 8 | P03 | Chạy XGBoost A/A+B trên cùng fold, lưu phạm vi tuning và so bốn cấu hình. Đối chiếu số người ở từng phép so sánh. |
| T03 | 26/02 | Thuỷ | 4 | P04, K04 | Kiểm tra rò rỉ, đối chiếu fold giữa các mô hình và chạy lại baseline từ môi trường sạch. Ghi lệnh, phiên bản, sai lệch và lỗi cần sửa. |
| P05 | 05/03 | Phương | 6 | P04, T03 | Đánh giá hiệu chuẩn ngoài fold, chốt mô hình, ngưỡng demo, tiêu chí chính, cách tính CI. Gắn mã phiên bản cấu hình trước mở test. |
| P06 | 12/03 | Phương | 7 | P05 | Chạy đánh giá giữ ngoài với bốn cấu hình đã khóa. Tạo bảng chỉ số, chênh lệch ghép cặp, đường hiệu chuẩn, giải thích SHAP và log chạy. |
| K05 | 15/03 | Kỳ | 5 | P06 | Hoàn thiện bảng mô tả cohort, bảng chuyển nguồn và phân tích theo tuổi/giới khi đủ ca. Đối soát mẫu số và ghi giới hạn nhóm ít ca. |
| P07 | 24/03 | Phương | 5 | P06 | Tích hợp pipeline đã khóa vào Flask, thêm kiểm tra schema, ngưỡng và giải thích. Bàn giao request/response mẫu dùng dữ liệu giả. |
| T04 | 31/03 | Thuỷ | 5 | P07 | Chạy bộ kiểm thử API và giao diện, so xác suất offline/API, rà câu chữ trong diabetes/web/rules.py. Bàn giao báo cáo lỗi và xác nhận các lỗi chặn đã được sửa. |
| K06 | 12/04 | Kỳ | 4 | K05 | Viết phần Dữ liệu và phần kết quả mô tả, bổ sung nguồn từng bảng và phụ lục từ điển biến. Phương kiểm tra với manifest. |
| T05 | 20/04 | Thuỷ | 4 | T04, K06 | Chạy lại lệnh sinh bảng từ phiên bản khóa, đối chiếu bảng–hình–văn bản. Bàn giao checklist tái lập, hướng dẫn demo và slide kiểm thử. |
| P08 | 30/04 | Phương | 7 | P06, K06, T05 | Tổng hợp phương pháp, kết quả chính và bàn luận. Kiểm tra thể thức nơi dự kiến nộp, trích dẫn, đóng góp tác giả và số liệu. Cả ba đọc bản PDF cuối. |

## Cách vận hành

Khi có Git remote, tạo một issue cho mỗi ID, dùng tên task, owner, hạn, phụ thuộc và tiêu chí ở bảng trên. Trước đó có thể theo dõi trực tiếp bằng bảng này. Mỗi tuần Phương chốt task đã xong, task tuần tới và trở ngại ảnh hưởng mốc gần nhất. Trạng thái dùng Backlog → Ready → In progress → Review → Done. Chuyển sang Ready khi các phụ thuộc đã nghiệm thu. Nếu bị chặn, ghi việc cần giải quyết, người xử lý và ngày xem lại. Chỉ đóng task khi người review kiểm tra được đầu ra và PR hoặc tài liệu bàn giao đã được liên kết.
