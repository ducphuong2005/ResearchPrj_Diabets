# Đề cương và yêu cầu nghiên cứu

## Quần thể và kết cục

Dự kiến chọn người từ 20 tuổi trong NHANES, chưa từng được thông báo mắc đái tháo đường, có HbA1c đo tại lần khảo sát. Loại thai kỳ đã biết. Ghi quy tắc riêng cho mã trả lời giáp ranh, từ chối, không biết và tình trạng dùng thuốc hạ đường huyết vào protocol trước khi trích cohort. Nhãn dương là HbA1c ≥ 6,5%. Một lần đo chỉ cho phép đánh giá kết cục xét nghiệm tại thời điểm khám. Tuyên bố dự báo mắc mới, xác nhận típ 2 hoặc hiệu quả ở Việt Nam cần bằng chứng khác. [Hướng dẫn diễn giải HbA1c](https://www.niddk.nih.gov/health-information/diagnostic-tests/a1c-test/)

## Đặc tả dữ liệu

- Kỳ lập manifest theo chu kỳ gồm nguồn, thành phần NHANES, URL, ngày tải, checksum và phiên bản script. Tổng hợp bảng nhiều lần đo về một dòng mỗi người trước khi nối qua SEQN. Kiểm tra số dòng và số người trước/sau từng phép nối. [Hướng dẫn của CDC](https://wwwn.cdc.gov/nchs/nhanes/tutorials/Datasets.aspx)
- Mỗi biến có tên gốc, chu kỳ, đơn vị, điều kiện được hỏi, mã thiếu, quy tắc quy đổi và thời điểm sẵn có. Nhóm A gồm tuổi, giới, BMI, vòng bụng, huyết áp. Nhóm B ưu tiên hút thuốc và vận động, bổ sung rượu bia hoặc ăn uống khi câu hỏi và đơn vị tương thích qua các chu kỳ. Ghi công thức tổng hợp các lần đo huyết áp và quy đổi vận động. Phân biệt bỏ qua câu hỏi theo thiết kế với trả lời bằng 0.
- Chỉ dùng HbA1c để tạo nhãn. Loại chỉ số định danh, glucose xét nghiệm, thuốc điều trị và thông tin sau chẩn đoán khỏi đầu vào. Ghi số bị loại theo từng lý do, số ca dương và tỷ lệ thiếu từng biến theo chu kỳ. Chốt một tập người chung cho cả A và A+B.
- Giai đoạn khả thi chỉ xem độ phủ, số ca và khả năng ước lượng chỉ số ở từng chu kỳ. Kỳ đề xuất chu kỳ giữ ngoài theo thời gian. Nếu quá ít ca dương để ước lượng độ nhạy với độ chính xác đã thống nhất, bổ sung chu kỳ tương thích hoặc thu hẹp số biến trước khi khóa. Ghi lại thay đổi. Nếu chỉ còn kiểm định nội bộ, đổi mô tả kết quả tương ứng.
- Tệp `data/processed/diabetes.csv` có 1.233 dòng đã bao gồm Pima (768) và Type2 (465). Đọc hai nguồn riêng, tạo nhãn nguồn, rà dòng trùng. Đối chiếu huyết áp tâm trương, đơn vị glucose, ý nghĩa insulin bằng 0, độ dày da và cách mã hóa tiền sử gia đình. Chỉ đánh giá chuyển nguồn trên biến và nhãn đủ tương thích. Dùng biến chung đã xác minh, huấn luyện và kiểm tra theo cả hai chiều. Ghi rõ hạn chế khi định nghĩa Outcome khác nhau. Giữ MIMIC ngoài cohort chính vì quần thể là bệnh nhân nội viện.
- Dữ liệu cá thể và manifest chứa ID lưu cục bộ trong data/. Git chỉ lưu script, cấu hình, checksum nguồn và bảng tổng hợp đã rà soát.

## Huấn luyện và quyết định mô hình

1. Tách chu kỳ test trước. Trên tập phát triển dùng cùng các fold phân tầng, seed và danh sách người cho mọi cấu hình. Chỉ fit imputer, scaler, bộ mã hóa và chọn siêu tham số trên phần train của fold. Tách validation nội bộ nếu cần early stopping. Lưu cấu hình tìm kiếm và phiên bản môi trường.
2. Bốn cấu hình bắt buộc là Logistic(A), Logistic(A+B), XGBoost(A), XGBoost(A+B). Dùng trung vị và mã hóa biến phân loại làm điểm xuất phát, chuẩn hóa biến số cho logistic. So với trọng số lớp trên tập phát triển. Nếu thử tái lấy mẫu, dùng kỹ thuật phù hợp cho biến hỗn hợp trong fold train. Giữ tỷ lệ lớp thực ở validation/test. Có thể thêm RF khi bốn cấu hình đã chạy xong. BiLSTM trong diabetes/ml/model.py nhận một bước thời gian, dùng làm đối chứng tái lập trên CSV.
3. Dùng dự đoán ngoài fold trên tập phát triển để kiểm tra hiệu chuẩn và chọn cách hiệu chuẩn nếu cần. Huấn luyện lại pipeline bằng tập phát triển. Khóa cột đầu vào, tham số, cách hiệu chuẩn, seed và mã phiên bản trước lần chạy test cuối.
4. **So sánh chính** dùng ngân sách đề xuất 10% người được xét nghiệm. Xếp hạng cùng tập người theo từng mô hình, chọn cùng số người, chốt quy tắc xử lý điểm hòa trước test. So số ca dương phát hiện được của A+B với A trong từng họ mô hình. Quy đổi trên 1.000 người và ghi số đếm gốc. Với demo cần ngưỡng cố định, lấy ngưỡng từ tập phát triển rồi báo tỷ lệ được chọn thực tế trên test.
5. Báo AUROC, AUPRC, độ nhạy, độ đặc hiệu, PPV, F1, accuracy, Brier và đường hiệu chuẩn. Tính khoảng tin cậy 95% cho chênh lệch bằng tái lấy mẫu ghép cặp, dùng cùng người ở từng lần lặp cho hai mô hình. Phân tích chính mô tả mẫu nghiên cứu. Nếu suy rộng cho dân số, xác định trọng số đúng thành phần, chu kỳ, tầng và cụm, đồng thời tính phương sai theo thiết kế khảo sát.
6. Chọn mô hình từ tập phát triển theo số ca phát hiện ở ngân sách đã chốt rồi xét hiệu chuẩn và độ đơn giản khi kết quả gần nhau. Mục tiêu AUC 0,80 trong thuyết minh là mốc để đối chiếu. Báo cả kết quả dưới mục tiêu. SHAP mô tả đóng góp vào điểm của mô hình, không suy diễn nhân quả.

## Bản thảo và demo

| Phần | Bằng chứng cần nộp |
|---|---|
| Mở đầu và công trình liên quan | Nhu cầu sàng lọc, giả thuyết về giá trị bổ sung của lối sống, đối chiếu bài BiLSTM và phân biệt với bài dự báo tim mạch ở người đã mắc bệnh. |
| Phương pháp | Sơ đồ chọn mẫu, bảng biến, định nghĩa nhãn, chu kỳ, quy trình chống rò rỉ, ngân sách sàng lọc và cấu hình tái lập. |
| Kết quả | Bảng 1 mô tả cohort và thiếu dữ liệu. Bảng 2 so bốn cấu hình cùng khoảng tin cậy. Hình hiệu chuẩn, hình giải thích, bảng phụ chuyển nguồn CSV. |
| Bàn luận | Mức tăng tuyệt đối, chi phí hỏi thêm, sai số, thiên lệch tự báo cáo, kết cục một lần đo và giới hạn chuyển quần thể. |
| Demo Flask | Nhập đúng schema và đơn vị của mô hình cuối. Trả xác suất đã hiệu chuẩn, phiên bản mô hình, ngưỡng và yếu tố giải thích. Rà từng quy tắc trong diabetes/web/rules.py trước khi hiển thị. Không coi đầu vào bỏ trống là số 0. |
| Phụ lục | Manifest nguồn, cấu hình khóa, lệnh dựng lại bảng/hình và log kiểm thử tổng hợp. |
