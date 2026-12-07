# Quy trình push và pull request

## Thiết lập và quyền

Remote origin của nhóm trỏ tới `ducphuong2005/ResearchPrj_Diabets`. Quy ước dưới đây dùng main. Nếu remote đã có lịch sử, làm việc từ bản clone của remote. Trên nền tảng có hỗ trợ, Phương bật bảo vệ main, yêu cầu PR, ít nhất một approval từ người khác tác giả, giải quyết hết nhận xét và vượt qua các kiểm tra CI đã cấu hình. Quy tắc review vẫn áp dụng thủ công khi chưa có CI hoặc branch protection.

## Một nhánh cho một task

Dùng dạng feat/P03-logistic, data/K02-cohort, test/T02-cohort hoặc docs/K06-du-lieu. Trước khi tạo nhánh, đồng bộ main. Chỉ stage tệp thuộc task. Ví dụ sau giả định đã có remote origin và issue P03 đang được triển khai.

```sh
git switch main
git pull --ff-only origin main
git switch -c feat/P03-logistic
# Sau khi hoàn thành thay đổi trong diabetes/ml/train.py
git add -- diabetes/ml/train.py
git diff --cached --stat
git diff --cached
git diff --cached --check
git commit -m "feat(P03): thêm baseline logistic"
git push -u origin feat/P03-logistic
```

Trước mỗi push, xem git status --short và rà cả danh sách tệp lẫn diff. Lưu dữ liệu đầu vào ở data/ hoặc references/, dự đoán và checkpoint ở outputs/ hoặc artifacts/. Chỉ đưa lên Git cấu hình, script, fixture giả, bảng tổng hợp đã rà và bản thảo được phép chia sẻ. .gitignore chỉ áp dụng tự động cho tệp chưa được track. Nếu phát hiện dữ liệu đã được track hoặc đã push, dừng chia sẻ nhánh và báo Phương để xử lý phạm vi ảnh hưởng. Cấm push trực tiếp hoặc force-push lên main.

## Nội dung PR

Tiêu đề dùng dạng `[P03] Thêm baseline logistic cho nhóm biến A và A+B`. Trong phần mô tả điền đủ các mục sau.

- **Task và người review** — ID backlog, liên kết issue, tiêu chí nghiệm thu.
- **Thay đổi** — tệp chính, giả định, ảnh hưởng đến cohort, nhãn, fold hoặc kết quả.
- **Bằng chứng** — lệnh thực chạy, trạng thái, số đếm tổng hợp hoặc ảnh demo dùng dữ liệu giả. Nếu chỉ sửa tài liệu, ghi các liên kết và nội dung đã đối chiếu.
- **Tái lập** — seed, mã cấu hình, phiên bản dữ liệu và bảng nào cần tạo lại nếu liên quan.
- **Phần còn mở** — lỗi hoặc giới hạn và task theo dõi.

## Ai duyệt và cách merge

| Loại PR | Reviewer chính | Điểm phải kiểm tra |
|---|---|---|
| Cohort, nhãn, tiền xử lý do Kỳ viết | Phương | Đúng protocol, đơn vị và ranh giới train/test. Thuỷ chạy ca thử liên quan. |
| Pipeline, mô hình hoặc phân tích do Phương viết | Kỳ | So cấu hình, fold, mẫu số, khả năng tái lập. Thuỷ xác nhận kết quả QA khi thay đổi đầu ra. |
| Kiểm thử hoặc tài liệu QA do Thuỷ viết | Kỳ cho dữ liệu, Phương cho API/mô hình | Kiểm tra kỳ vọng bằng ví dụ độc lập và bằng chứng chạy. |
| Bản thảo cuối | Hai thành viên còn lại | Đối chiếu số liệu, tài liệu tham khảo và giới hạn kết luận. |

Tác giả xử lý nhận xét và push vào cùng nhánh. Nếu đổi nhãn, cách chia tập hoặc công thức metric sau review, yêu cầu reviewer kiểm tra lại. Khi đủ điều kiện, người có quyền merge dùng squash merge, giữ ID task trong tiêu đề. Gắn PR vào issue, ghi đường dẫn bằng chứng và chuyển Done. Với phiên bản dùng để khóa thí nghiệm hoặc nộp bài, Phương ghi commit chính xác trong manifest.
