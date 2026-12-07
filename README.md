# Dự án nghiên cứu sàng lọc đái tháo đường

[Kế hoạch bài báo và backlog của nhóm](docs/README.md)

| Thư mục | Nội dung |
|---|---|
| `diabetes/ml/` | Mô hình BiLSTM và pipeline huấn luyện hiện tại. |
| `diabetes/web/` | Ứng dụng Flask, quy tắc, template và tài nguyên tĩnh. |
| `scripts/` | Tiện ích tạo dữ liệu giả để thử nghiệm. |
| `docs/` | Đề cương, phân công, tiêu chí kiểm thử và quy trình Git. |
| `references/` | Bài báo và tài liệu nguồn của nhóm, lưu cục bộ. |
| `data/raw/` | Hai CSV nguồn và thư mục MIMIC-IV, lưu cục bộ. |
| `data/processed/` | Bảng đã gộp dùng cho huấn luyện hiện tại. |
| `data/synthetic/` | Đầu ra của tiện ích tạo dữ liệu giả. |
| `artifacts/` | Model, scaler và imputer, lưu cục bộ. |

## Chạy từ thư mục gốc

Kích hoạt môi trường Python của dự án và cài các gói trong `requirements.txt`. Để mở demo với model và ba tệp tiền xử lý đã có trong `artifacts/`, chạy lệnh sau rồi truy cập http://127.0.0.1:5000.

```sh
python -m diabetes.web.app
```

Để huấn luyện lại, đặt bảng gộp tại `data/processed/diabetes.csv`. Lệnh dưới đây chạy kiểm định chéo rồi ghi model và bộ tiền xử lý mới vào `artifacts/`.

```sh
python -m diabetes.ml.train
```

Để tạo một bảng giả riêng ở `data/synthetic/diabetes.csv`, chạy `python -m scripts.data_gen`.
