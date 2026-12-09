import os
from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
CLEAN_DIR = DATA_DIR / "cleaned"
REPORTS_DIR = BASE_DIR / "project" / "reports"

os.makedirs(CLEAN_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

summary_rows = []


def add_summary(name, raw_rows, df, u_col, q_col, c_col, t_col, has_ts, y_col):
    seq = df.groupby(u_col).size()
    row = {
        "dataset": name,
        "raw_rows": raw_rows,
        "cleaned_rows": len(df),
        "cols": df.shape[1],
        "n_users": int(df[u_col].nunique()),
        "n_questions": int(df[q_col].nunique(dropna=True)) if q_col else 0,
        "n_concepts": int(df[c_col].nunique(dropna=True)) if c_col else 0,
        "seq_min": int(seq.min()),
        "seq_max": int(seq.max()),
        "seq_mean": round(float(seq.mean()), 2),
        "seq_median": float(seq.median()),
        "seq_std": round(float(seq.std(ddof=1)), 2) if len(seq) > 1 else 0.0,
        "correct_mean": round(float(df[y_col].mean()), 4) if y_col else None,
        "user_col": u_col,
        "question_col": q_col or "N/A",
        "concept_col": c_col or "N/A",
        "order_or_time_col": t_col,
        "has_real_timestamp": has_ts,
        "label_col": y_col or "N/A",
    }
    summary_rows.append(row)


# 1. ASSIST09
print("Cleaning ASSIST09.csv...")
df09 = pd.read_csv(DATA_DIR / "ASSIST09.csv", encoding="latin1", low_memory=False)
raw09 = len(df09)
df09 = df09.drop_duplicates(subset=["order_id"], keep="first")
df09 = df09.dropna(subset=["skill_id"]).copy()
df09["skill_id"] = df09["skill_id"].astype("int64")
df09.loc[df09["ms_first_response"] < 0, "ms_first_response"] = np.nan
df09.loc[df09["overlap_time"] < 0, "overlap_time"] = np.nan
df09 = df09.sort_values(["user_id", "order_id"]).reset_index(drop=True)
df09.to_parquet(CLEAN_DIR / "ASSIST09_clean.parquet", index=False)
add_summary("ASSIST09", raw09, df09, "user_id", "problem_id", "skill_id", "order_id", False, "correct")

# 2. ASSIST15
print("Cleaning ASSIST15.csv...")
df15 = pd.read_csv(DATA_DIR / "ASSIST15.csv", encoding="utf-8", low_memory=False)
raw15 = len(df15)
df15 = df15.drop_duplicates(subset=["log_id"], keep="first")
df15 = df15.sort_values(["user_id", "log_id"]).reset_index(drop=True)
df15.to_parquet(CLEAN_DIR / "ASSIST15_clean.parquet", index=False)
add_summary("ASSIST15", raw15, df15, "user_id", None, "sequence_id", "log_id", False, "correct")

# 3. ASSIST17
print("Cleaning ASSIST17.csv...")
df17 = pd.read_csv(DATA_DIR / "ASSIST17.csv", encoding="utf-8", low_memory=False)
raw17 = len(df17)
df17 = df17.drop_duplicates(subset=["action_num"], keep="first").copy()
df17.loc[df17["MCAS"] == -999, "MCAS"] = np.nan
df17.loc[df17["timeSinceSkill"] < 0, "timeSinceSkill"] = np.nan
df17["Ln-1"] = pd.to_numeric(df17["Ln-1"], errors="coerce")
df17["Ln"] = pd.to_numeric(df17["Ln"], errors="coerce")
df17 = df17.sort_values(["studentId", "startTime", "action_num"]).reset_index(drop=True)
df17.to_parquet(CLEAN_DIR / "ASSIST17_clean.parquet", index=False)
add_summary("ASSIST17", raw17, df17, "studentId", "problemId", "skill", "startTime", True, "correct")

# 4. ASSIST12_sample_5000
print("Cleaning ASSIST12_sample_5000.csv...")
df12 = pd.read_csv(DATA_DIR / "samples_5000" / "ASSIST12_sample_5000.csv", encoding="utf-8", low_memory=False)
raw12 = len(df12)
df12 = df12.drop_duplicates(subset=["problem_log_id"], keep="first").copy()
df12["start_time"] = pd.to_datetime(df12["start_time"], format="mixed")
df12["end_time"] = pd.to_datetime(df12["end_time"], format="mixed")
df12 = df12.sort_values(["user_id", "start_time", "problem_log_id"]).reset_index(drop=True)
df12.to_parquet(CLEAN_DIR / "ASSIST12_sample_5000_clean.parquet", index=False)
add_summary("ASSIST12_sample_5000", raw12, df12, "user_id", "problem_id", "skill_id", "start_time", True, "correct")

# 5. EdNet-KT1_sample_5000
print("Cleaning EdNet-KT1_sample_5000.csv...")
df_ed = pd.read_csv(DATA_DIR / "samples_5000" / "EdNet-KT1_sample_5000.csv", encoding="utf-8", low_memory=False)
raw_ed = len(df_ed)
df_ed = df_ed.dropna(subset=["user_answer"]).copy()
df_ed = df_ed.sort_values(["user_id", "timestamp", "solving_id"]).reset_index(drop=True)
df_ed.to_parquet(CLEAN_DIR / "EdNet-KT1_sample_5000_clean.parquet", index=False)
add_summary("EdNet-KT1_sample_5000", raw_ed, df_ed, "user_id", "question_id", None, "timestamp", True, None)

# Save summary_stats.csv
summary_df = pd.DataFrame(summary_rows)
summary_path = REPORTS_DIR / "summary_stats.csv"
summary_df.to_csv(summary_path, index=False)
print("\nSaved summary_stats.csv:")
print(summary_df.to_string(index=False))

