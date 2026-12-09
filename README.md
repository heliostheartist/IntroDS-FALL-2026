# IntroDS-FALL-2026 — ReKT paper review

Repository cho project môn học: đọc, phân tích và trình bày lại bài báo **“Revisiting Knowledge Tracing: A Simple and Powerful Model”** (ACM Multimedia 2024). Repo gồm mã nguồn và bài báo tham khảo của tác giả, cùng tài liệu, phân tích dữ liệu và kết quả do nhóm thực hiện.

## Nguồn bài báo và mã nguồn gốc

**Bài báo:** Xiaoxuan Shen, Fenghua Yu, Yaqi Liu, Ruxia Liang, Qian Wan, Kai Yang, và Jianwen Sun. “Revisiting Knowledge Tracing: A Simple and Powerful Model.” *Proceedings of the 32nd ACM International Conference on Multimedia (MM ’24)*, 2024, tr. 263–272. [DOI: 10.1145/3664647.3681205](https://doi.org/10.1145/3664647.3681205).

- Bản paper được lưu tại [`docs/ReKT.pdf`](docs/ReKT.pdf).
- Mã nguồn do tác giả công bố: [lilstrawberry/ReKT trên GitHub](https://github.com/lilstrawberry/ReKT).

Thư mục `src/` trong repo này là bản mã nguồn ReKT dùng để tham khảo cho project. Phần nội dung trong `project/` và thống kê trong `project/reports/` là phần nhóm tổng hợp/phân tích; khi trích số liệu hay ý tưởng từ bài báo, cần dẫn đúng bảng/mục trong paper.

## Cấu trúc thư mục

```text
.
├── data/
│   ├── draft/              # Dataset nguồn; bị loại khỏi Git
│   ├── samples_5000/       # Các mẫu dữ liệu; bị loại khỏi Git
│   ├── cleaned/            # Dữ liệu đã làm sạch; được theo dõi trong Git
│   └── *.csv               # Dataset đầu vào ở cấp data; bị loại khỏi Git
├── docs/
│   └── ReKT.pdf            # Bài báo gốc
├── project/                # Tài liệu và sản phẩm của nhóm
│   ├── docs/               # Đề bài, phân công và ghi chú nhóm
│   ├── reports/            # Báo cáo EDA và bảng thống kê
│   └── scripts/            # Script EDA và làm sạch do nhóm viết
└── src/                    # Mã nguồn ReKT tham khảo từ repo tác giả
    ├── ASSIST09/           # Tiện ích và tiền xử lý ASSIST09
    └── rekt/               # Model, nạp dữ liệu và chạy huấn luyện
```

## Tài liệu và kết quả project

- [Yêu cầu project](project/docs/Project.md)
- [Phân công và checklist](project/docs/Task.md)
- [Báo cáo EDA hiện có](project/reports/dataset_eda.md)
- [Bảng thống kê hiện có](project/reports/summary_stats.csv)

Các file trong `data/cleaned/` được đưa vào repo để thành viên khác có thể dùng trực tiếp. Dữ liệu nguồn trong `data/draft/`, dữ liệu mẫu trong `data/samples_5000/` và CSV gốc ở cấp `data/` không được đưa lên Git; cần tải từ nguồn dataset tương ứng và tuân thủ điều khoản sử dụng của từng dataset.

## Chạy script phân tích

Chạy từ thư mục gốc repository. EDA đọc dataset CSV ở `data/`, dataset nguồn lớn trong `data/draft/`, và EdNet tại `data/draft/EdNet-KT1/KT1/`:

```bash
python project/scripts/eda_3_1.py
python project/scripts/clean_and_handover.py
```

EDA ghi kết quả vào `project/reports/eda_3_1.md`. Script làm sạch tạo Parquet trong `data/cleaned/` và cập nhật `project/reports/summary_stats.csv`. Cài các thư viện Python mà script yêu cầu trước khi chạy.

## Chạy mã ReKT tham khảo

Sau khi chuẩn bị đúng dataset và cấu hình theo `src/rekt/main.py`, chạy từ thư mục gốc:

```bash
PYTHONPATH=src python -m rekt.main
```

## Ghi nhận nguồn

Mã nguồn mô hình được tham khảo từ [lilstrawberry/ReKT](https://github.com/lilstrawberry/ReKT); bài báo được trích dẫn ở mục **Nguồn bài báo và mã nguồn gốc**. Các script EDA, bảng thống kê và nội dung project trong `project/` do nhóm bổ sung cho yêu cầu môn học.
