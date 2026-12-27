import pandas as pd
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))
vs = pd.read_csv(os.path.join(BASE, "data", "video_features_statistic_pure.csv"))

print("=== VIDEO STATISTIC shape:", vs.shape, "===\n")

# video_id
print("video_id")
print("  duplicates:", vs.duplicated("video_id").sum())
print("  nulls:", vs["video_id"].isna().sum())
print()

# All columns nulls
print("Nulls per column:")
nulls = vs.isna().sum()
print(nulls[nulls > 0].to_string())
print("  total null columns:", (nulls > 0).sum())
print()

# Negative values
num_cols = vs.select_dtypes(include=[np.number]).columns
neg = (vs[num_cols] < 0).sum()
print("Negative values per column:")
print(neg[neg > 0].to_string())
print("  total negative columns:", (neg > 0).sum())
print()

# play_cnt > show_cnt
if "play_cnt" in vs.columns and "show_cnt" in vs.columns:
    print("play_cnt > show_cnt:", (vs["play_cnt"] > vs["show_cnt"]).sum())
print()

# funnel consistency: engagement <= play_cnt
for col in ["like_cnt", "comment_cnt", "follow_cnt", "share_cnt"]:
    if col in vs.columns and "play_cnt" in vs.columns:
        print(f"{col} > play_cnt:", (vs[col] > vs["play_cnt"]).sum())
print("click_like_cnt > like_cnt:", (vs["click_like_cnt"] > vs["like_cnt"]).sum() if "click_like_cnt" in vs.columns and "like_cnt" in vs.columns else "n/a")
print()

# stats per column
print("Describe (count, mean, min, max):")
print(vs[num_cols].describe().loc[["count", "mean", "min", "max"]].to_string())
print()

# Cross-file coverage (needs log + user features + basic)
print("=== Cross-file coverage ===")
try:
    uf = pd.read_csv(os.path.join(BASE, "data", "user_features_pure.csv"))
    vb = pd.read_csv(os.path.join(BASE, "data", "video_features_basic_pure.csv"))
    log = pd.read_csv(os.path.join(BASE, "data", "log_random_4_22_to_5_08_pure.csv"), nrows=200000)
    print("log shape:", log.shape)
    print("users not in uf:", (~log["user_id"].isin(uf["user_id"])).sum())
    print("videos not in basic:", (~log["video_id"].isin(vb["video_id"])).sum())
    print("videos not in stat:", (~log["video_id"].isin(vs["video_id"])).sum())
except Exception as e:
    print("coverage check skipped:", e)
