# ReKT — đọc và trình bày lại bài báo

Repository này kết hợp mã nguồn và tài liệu tham khảo của bài báo **“Revisiting Knowledge Tracing: A Simple and Powerful Model” (ACM Multimedia 2024)** với phần phân tích dữ liệu và sản phẩm của project nhóm. Cấu trúc tách riêng hai phần để dễ biết đâu là tài liệu/mã tham khảo gốc, đâu là nội dung nhóm tự làm.

## Cấu trúc thư mục

```text
.
├── data/
│   ├── draft/              # Dataset nguồn dung lượng lớn
│   ├── samples_5000/       # Mẫu dùng cho phân tích
│   └── cleaned/            # Dataset đã làm sạch
├── docs/
│   └── ReKT.pdf            # Bài báo gốc
├── project/                # Tài liệu và kết quả do nhóm thực hiện
│   ├── Project.md          # Đề bài, yêu cầu và nguyên tắc chung
│   ├── Task.md             # Phân công và checklist chi tiết
│   ├── docs/Project.md     # Ghi chú/bàn giao phần dữ liệu
│   ├── reports/            # Báo cáo EDA và bảng thống kê hiện tại
│   └── scripts/            # Script EDA và làm sạch dữ liệu của nhóm
└── src/                    # Mã nguồn triển khai ReKT dùng làm tài liệu tham khảo
    ├── ASSIST09/           # Tiện ích và tiền xử lý ASSIST09
    └── rekt/               # Model, nạp dữ liệu và chạy huấn luyện
```

`src/` cùng `docs/ReKT.pdf` là phần tham khảo để đọc và đối chiếu bài báo. `project/` chứa yêu cầu, phân công, phân tích và các sản phẩm do nhóm thực hiện. Dataset trong `data/` là đầu vào cục bộ, không phải sản phẩm báo cáo; `data/draft/` giữ các nguồn dữ liệu thô dung lượng lớn, `data/samples_5000/` giữ mẫu và `data/cleaned/` giữ dữ liệu đã xử lý. Các dataset này bị loại khỏi Git; cần lấy từ nguồn dataset tương ứng.

## Phần project nhóm

- [Đề bài và yêu cầu](project/Project.md)
- [Phân công và checklist](project/Task.md)
- [Ghi chú phần phân tích dữ liệu](project/docs/Project.md)
- [Báo cáo EDA hiện có](project/reports/dataset_eda.md)
- [Bảng thống kê hiện có](project/reports/summary_stats.csv)

Các script giả định chạy từ thư mục gốc repository. EDA đọc các dataset nhỏ từ `data/`, các nguồn lớn từ `data/draft/`, và EdNet từ `data/draft/EdNet-KT1/KT1/`:

```bash
python project/scripts/eda_3_1.py
python project/scripts/clean_and_handover.py
```

EDA ghi báo cáo vào `project/reports/eda_3_1.md`; script làm sạch ghi Parquet vào `data/cleaned/` và cập nhật `project/reports/summary_stats.csv`.

## Tham khảo mã nguồn ReKT

Mã huấn luyện nằm trong `src/rekt/`. Sau khi chuẩn bị dataset theo định dạng mà `src/rekt/main.py` yêu cầu, có thể chạy từ thư mục gốc:

```bash
PYTHONPATH=src python -m rekt.main
```

Cài các thư viện Python mà script được chọn import trước khi chạy. Dataset gốc có thể có điều khoản phân phối riêng; hãy lấy từ nguồn chính thức và tuân thủ điều khoản đó.
