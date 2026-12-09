#!/usr/bin/env python3
"""Memory-aware EDA for the repository's KT datasets.

Run from the repository root: python project/scripts/eda_3_1.py
Use --save-samples to persist the student-level samples as CSV files.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import random
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
PROJECT = ROOT / "project"
LARGE_CSVS = {"ASSIST12.csv", "ASSIST17.csv"}
SAMPLE_SIZE = 5_000
SEED = 42
DESCRIPTIONS = {
    "user_id": "Học sinh/người học; đơn vị nhóm chuỗi và lấy mẫu.",
    "studentId": "Học sinh/người học (tên cột theo ASSIST17).",
    "question_id": "Định danh câu hỏi nếu dataset cung cấp.",
    "problem_id": "Định danh bài/câu hỏi (ASSIST09/12); có thể khác nghĩa với assistment_id.",
    "problemId": "Định danh câu hỏi/bài tập (ASSIST17).",
    "assistment_id": "Định danh hoạt động Assistments; không nhất thiết là problem_id.",
    "skill_id": "Định danh kỹ năng/concept; ASSIST09 có thể chứa nhiều skill nối bằng dấu gạch dưới.",
    "skill": "Tên/mã kỹ năng/concept.",
    "correct": "Nhãn kết quả đúng/sai (thường 1/0).",
    "order_id": "Thứ tự/số thứ tự bản ghi, không phải thời gian lịch.",
    "start_time": "Thời gian bắt đầu dạng thời gian thực nếu parse được.",
    "startTime": "Thời điểm bắt đầu; ASSIST17 thường là epoch/time numeric.",
    "timestamp": "Thời điểm tương tác nếu nguồn có cung cấp.",
    "log_id": "Định danh bản ghi/log, không tự khẳng định là timestamp.",
    "sequence_id": "Định danh sequence/assignment, không nhất thiết là thứ tự thời gian.",
    "original": "Cờ phân biệt câu hỏi gốc/scaffolding trong Assistments.",
    "attempt_count": "Số lần thử/attempt liên quan bản ghi.",
    "ms_first_response": "Thời gian phản hồi đầu tiên, thường tính mili giây.",
    "hint_count": "Số hint đã dùng.",
    "hint_total": "Tổng hint khả dụng.",
    "answer_type": "Loại câu trả lời/câu hỏi.",
    "problem_type": "Loại câu hỏi/bài tập.",
    "template_id": "Mã template/kiểu mẫu câu hỏi.",
    "assignment_id": "Định danh assignment/bài tập giao.",
}


def sampled_users(values, n=SAMPLE_SIZE):
    unique = pd.Series(values).dropna().drop_duplicates().tolist()
    return set(random.Random(SEED).sample(unique, min(n, len(unique))))


def load_large_csv(path: Path) -> tuple[pd.DataFrame, int, int]:
    """First pass finds distinct users; second pass retains every row for sampled users."""
    # ASSIST12 has a quoted header; chunk iteration avoids loading its ~3 GB source.
    user_col = "studentId" if path.name == "ASSIST17.csv" else "user_id"
    users = set()
    for chunk in pd.read_csv(path, usecols=[user_col], chunksize=250_000, low_memory=False):
        users.update(chunk[user_col].dropna().unique().tolist())
    selected = set(random.Random(SEED).sample(list(users), min(SAMPLE_SIZE, len(users))))
    parts = []
    total_rows = 0
    for chunk in pd.read_csv(path, chunksize=250_000, low_memory=False):
        total_rows += len(chunk)
        parts.append(chunk[chunk[user_col].isin(selected)])
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(), len(users), total_rows


def load_ednet(folder: Path) -> tuple[pd.DataFrame, int, list[Path]]:
    files = sorted(folder.glob("*.csv"))
    selected = random.Random(SEED).sample(files, min(SAMPLE_SIZE, len(files)))
    frames = []
    for path in selected:
        frame = pd.read_csv(path)
        frame.insert(0, "user_id", path.stem)
        frames.append(frame)
    return (pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(), len(files), selected)


def describe(name: str, df: pd.DataFrame, report) -> None:
    print(f"\n{'=' * 88}\n{name}: {len(df):,} rows x {len(df.columns):,} columns")
    print("df.head():")
    print(df.head().to_string(index=False, max_cols=30))
    print("\ndf.info():")
    df.info(verbose=True, show_counts=True)
    report.write(f"\n## {name}\n\nKích thước: **{len(df):,} dòng × {len(df.columns):,} cột**.\n\n")
    report.write("| Cột | dtype | Non-null | Giá trị mẫu | Ý nghĩa KT / ghi chú |\n|---|---|---:|---|---|\n")
    for col in df.columns:
        s = df[col]
        vals = s.dropna().drop_duplicates().head(3).tolist()
        sample = "; ".join(str(v)[:70] for v in vals).replace("|", "\\|") or "—"
        meaning = DESCRIPTIONS.get(col, "Thuộc tính phụ/metadata; diễn giải theo tên cột và schema nguồn.")
        report.write(f"| `{col}` | `{s.dtype}` | {int(s.notna().sum()):,} | {sample} | {meaning} |\n")
    report.write("\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save-samples", action="store_true", help="lưu các DataFrame đã nạp vào data/samples_5000/")
    parser.add_argument("--report", type=Path, default=PROJECT / "reports" / "eda_3_1.md")
    args = parser.parse_args()
    if not DATA.is_dir():
        print(f"Không tìm thấy {DATA}", file=sys.stderr)
        return 2
    args.report.parent.mkdir(parents=True, exist_ok=True)
    sample_dir = DATA / "samples_5000"
    if args.save_samples:
        sample_dir.mkdir(parents=True, exist_ok=True)
    with args.report.open("w", encoding="utf-8") as report:
        report.write("# EDA dữ liệu Knowledge Tracing (mục 3.1)\n\n")
        report.write(f"Lấy mẫu user với `random_state={SEED}`; mẫu theo người học giữ nguyên tất cả dòng tương tác của họ.\n")
        csv_paths = sorted(DATA.glob("*.csv")) + sorted((DATA / "draft").glob("*.csv"))
        for path in csv_paths:
            if path.name in LARGE_CSVS:
                df, n_users, n_rows = load_large_csv(path)
                print(f"\n{path.name}: nguồn {n_rows:,} dòng, {n_users:,} user; sau lấy mẫu {df['studentId' if path.name == 'ASSIST17.csv' else 'user_id'].nunique():,} user")
                report.write(f"\n> Nguồn: {n_rows:,} dòng / {n_users:,} user; bảng dưới đây là toàn bộ tương tác của tối đa 5.000 user được lấy mẫu.\n")
            else:
                df = pd.read_csv(path, low_memory=False)
            describe(path.stem, df, report)
            if args.save_samples:
                df.to_csv(sample_dir / path.name, index=False)
        ednet_dir = DATA / "draft" / "EdNet-KT1" / "KT1"
        if ednet_dir.is_dir():
            df, n_users, selected = load_ednet(ednet_dir)
            print(f"\nEdNet-KT1: nguồn {n_users:,} user-file; sau lấy mẫu {len(selected):,} user")
            report.write(f"\n> Nguồn: {n_users:,} file user; đã lấy {len(selected):,} file với seed {SEED}. `user_id` được suy ra từ tên file `u<id>.csv`.\n")
            describe("EdNet-KT1", df, report)
            if args.save_samples:
                df.to_csv(sample_dir / "EdNet-KT1_sample.csv", index=False)
        report.write("\n## Ghi chú bàn giao KT\n\n- Kiểm tra schema từng nguồn trước khi chuẩn hóa tên cột: `problem_id`/`problemId`, `skill_id`/`skill`, và `user_id`/`studentId` khác nhau.\n- ASSIST09 có `order_id` để sắp xếp; code tác giả dùng nó làm thứ tự, đồng thời lọc trùng `order_id`.\n- EdNet có thứ tự theo dòng trong file user; trường thời gian cần xác nhận trực tiếp từ cột nguồn, không suy ra timestamp từ thứ tự dòng.\n- Dữ liệu thô EDA không được mã hóa ID và không tạo train/valid/test.\n")
    print(f"\nĐã ghi báo cáo: {args.report}")
    if args.save_samples:
        print(f"Đã lưu các bảng sample tại: {sample_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
