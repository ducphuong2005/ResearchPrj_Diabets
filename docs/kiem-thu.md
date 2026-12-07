# Kiểm thử và tái lập kết quả

Thuỷ quản lý danh sách dưới đây. Kỳ xử lý lỗi dữ liệu. Phương xử lý lỗi pipeline, mô hình và API. Mỗi lần chạy ghi ngày, commit, môi trường, mã cấu hình, kết quả thực tế, kết quả mong đợi và trạng thái đạt/chưa đạt. Ví dụ chia sẻ trong PR dùng dữ liệu giả.

| ID | Thao tác kiểm tra | Điều kiện đạt |
|---|---|---|
| QA01 | Nối bảng giả có hai lần đo của cùng người, một người thiếu bảng hỏi và một người bị loại. | Một dòng cho mỗi người đủ điều kiện. Bảng đếm giải thích được từng dòng mất hoặc giữ. |
| QA02 | Đưa vào ba trường hợp HbA1c 6,4%, 6,5% và thiếu. Thử mã từ chối, “không hút” và câu hỏi bỏ qua. | Nhãn lần lượt là 0, 1, loại khỏi phân tích. Bảng hỏi giữ đúng ý nghĩa mã theo từ điển. |
| QA03 | So tập ID train/validation/test, bộ cột, folds và tập ID A với A+B. | Giao giữa các tập chia bằng rỗng. Hai cấu hình có cùng người và fold. HbA1c, ID và biến sau chẩn đoán vắng mặt trong đầu vào. |
| QA04 | Thay phân bố của một fold validation trên fixture rồi fit lại phần train cố định. | Tham số imputer/scaler fit từ train giữ nguyên. Tái lấy mẫu chỉ thay số lượng train. |
| QA05 | Dùng ví dụ có điểm hòa ở ranh giới top 10%; đối chiếu đếm tay TP, FP, FN, số người được chọn và chênh lệch ghép cặp. | Hai mô hình chọn đúng cùng ngân sách theo quy tắc khóa. Mọi mẫu bootstrap giữ nguyên cặp dự đoán của một người. |
| QA06 | Chạy baseline hai lần với seed, môi trường và đầu vào cố định. | Số mẫu, fold và schema trùng khớp. Metric và xác suất nằm trong sai số đã ghi trước khi chạy. |
| QA07 | Gửi mẫu hợp lệ, thiếu trường bắt buộc, bỏ trống biến cho phép thiếu, sai đơn vị theo schema, chuỗi sai kiểu và giá trị ngoài miền. | Mẫu hợp lệ nhận đủ trường đầu ra. Đầu vào sai bị từ chối có thông báo. Giá trị thiếu hợp lệ đi qua đúng imputer. |
| QA08 | So kết quả từ Flask và pipeline offline trên cùng fixture, gồm trường hợp hai bên ngưỡng. | Xác suất khớp trong dung sai đã chốt, cùng phân loại, phiên bản, chiều ảnh hưởng và đơn vị. Nội dung giao diện mô tả đúng kết cục một lần đo. |
| QA09 | Từ phiên bản khóa, dựng lại bảng và hình rồi đối chiếu bản thảo. | Khớp số người, số ca, mẫu số, mức làm tròn, CI và phiên bản. Không có ID, dự đoán cá thể hoặc đường dẫn riêng trong gói chia sẻ. |

**Trước khi mở test cuối:** Thuỷ đối chiếu QA01–QA06 trên fixture hoặc dữ liệu phát triển, Kỳ xác nhận cohort, Phương ghi commit, checksum, cấu hình đã khóa. Nếu phát hiện lỗi sau khi mở test, lập biên bản nêu lỗi, ảnh hưởng, phiên bản sửa và kết quả cần chạy lại. Gắn nhãn phân tích bổ sung khi lựa chọn mới chịu ảnh hưởng từ kết quả test.

**Trước khi bàn giao:** QA07–QA09 đạt. Phụ lục ghi thứ tự lệnh từ lấy dữ liệu, tạo cohort, train, evaluate đến sinh bảng; seed, phiên bản gói và thời gian chạy tham khảo. Mỗi hình và bảng có script hoặc lệnh sinh lại cùng mã lần chạy.
