import pandas as pd
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))
vb = pd.read_csv(os.path.join(BASE, "data", "video_features_basic_pure.csv"))

print("=== VIDEO BASIC shape:", vb.shape, "===\n")

# video_id
print("video_id")
print("  duplicates:", vb.duplicated("video_id").sum())
print("  nulls:", vb["video_id"].isna().sum())
print()

# author_id
print("author_id")
print("  nulls:", vb["author_id"].isna().sum())
print("  unique authors:", vb["author_id"].nunique())
print()

# video_type
print("video_type")
print(vb["video_type"].value_counts(dropna=False).to_string())
print("  nulls:", vb["video_type"].isna().sum())
print()

# upload_dt
print("upload_dt")
print("  nulls:", vb["upload_dt"].isna().sum())
print("  min:", vb["upload_dt"].min(), "max:", vb["upload_dt"].max())
print()

# upload_type
print("upload_type")
print(vb["upload_type"].value_counts(dropna=False).to_string())
print("  nulls:", vb["upload_type"].isna().sum())
print()

# visible_status
print("visible_status")
print(vb["visible_status"].value_counts(dropna=False).to_string())
print("  nulls:", vb["visible_status"].isna().sum())
print()

# video_duration
print("video_duration")
print("  nulls:", vb["video_duration"].isna().sum())
print("  min:", vb["video_duration"].min(), "max:", vb["video_duration"].max())
print("  ==0 count:", (vb["video_duration"] == 0).sum())
print()

# server_width
print("server_width")
print("  nulls:", vb["server_width"].isna().sum())
print("  ==0 count:", (vb["server_width"] == 0).sum())
print("  min:", vb["server_width"].min(), "max:", vb["server_width"].max())
print()

# server_height
print("server_height")
print("  nulls:", vb["server_height"].isna().sum())
print("  ==0 count:", (vb["server_height"] == 0).sum())
print("  min:", vb["server_height"].min(), "max:", vb["server_height"].max())
print()

# music_id
print("music_id")
print("  nulls:", vb["music_id"].isna().sum())
print("  unique:", vb["music_id"].nunique())
print()

# music_type
print("music_type")
print("  nulls:", vb["music_type"].isna().sum())
print("  unique:", vb["music_type"].nunique())
print(vb["music_type"].value_counts(dropna=False).head(20).to_string())
print()

# tag
print("tag")
print("  nulls:", vb["tag"].isna().sum())
print("  unique:", vb["tag"].nunique())
print()

# Cross-file coverage (needs log + user features + stat)
print("=== Cross-file coverage ===")
try:
    uf = pd.read_csv(os.path.join(BASE, "data", "user_features_pure.csv"))
    vs = pd.read_csv(os.path.join(BASE, "data", "video_features_statistic_pure.csv"))
    log = pd.read_csv(os.path.join(BASE, "data", "log_random_4_22_to_5_08_pure.csv"), nrows=200000)
    print("log shape:", log.shape)
    print("users not in uf:", (~log["user_id"].isin(uf["user_id"])).sum())
    print("videos not in basic:", (~log["video_id"].isin(vb["video_id"])).sum())
    print("videos not in stat:", (~log["video_id"].isin(vs["video_id"])).sum())
except Exception as e:
    print("coverage check skipped:", e)
