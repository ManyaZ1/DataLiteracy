import pandas as pd
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))
uf = pd.read_csv(os.path.join(BASE, "data", "user_features_pure.csv"))

print("=== USER FEATURES shape:", uf.shape, "===\n")

# 1. user_id
print("1. user_id")
print("  duplicates:", uf.duplicated("user_id").sum())
print("  nulls:", uf["user_id"].isna().sum())
print()

# 2. user_active_degree
print("2. user_active_degree")
print(uf["user_active_degree"].value_counts().to_string())
unexpected = set(uf["user_active_degree"].unique()) - {"high_active", "full_active", "middle_active", "low_active", "2_14_day_new"}
print("  unexpected vs README 5:", unexpected)
print()

# 3. is_lowactive_period
print("3. is_lowactive_period")
print("  value_counts:", uf["is_lowactive_period"].value_counts().to_dict())
print("  all 0:", (uf["is_lowactive_period"] == 0).all())
print("  nulls:", uf["is_lowactive_period"].isna().sum())
print()

# 4. is_live_streamer
print("4. is_live_streamer")
print(uf["is_live_streamer"].value_counts(dropna=False).to_string())
print("  -124 count:", (uf["is_live_streamer"] == -124).sum())
print("  nulls:", uf["is_live_streamer"].isna().sum())
print()

# 5. is_video_author
print("5. is_video_author")
print(uf["is_video_author"].value_counts(dropna=False).to_string())
print("  nulls:", uf["is_video_author"].isna().sum())
print()

# 6. follow_user_num
print("6. follow_user_num")
print("  nulls:", uf["follow_user_num"].isna().sum())
print("  min:", uf["follow_user_num"].min(), "max:", uf["follow_user_num"].max())
print()

# 7. follow_user_num_range
print("7. follow_user_num_range")
print(uf["follow_user_num_range"].value_counts(dropna=False).to_string())
print("  nulls:", uf["follow_user_num_range"].isna().sum())
print()

# 8. fans_user_num
print("8. fans_user_num")
print("  nulls:", uf["fans_user_num"].isna().sum())
print("  min:", uf["fans_user_num"].min(), "max:", uf["fans_user_num"].max())
print()

# 9. fans_user_num_range
print("9. fans_user_num_range")
print(uf["fans_user_num_range"].value_counts(dropna=False).to_string())
print("  nulls:", uf["fans_user_num_range"].isna().sum())
print('  fans_user_num==0 count:', (uf["fans_user_num"] == 0).sum())
print('  fans_user_num_range=="0" count:', (uf["fans_user_num_range"] == "0").sum())
print()

# 10. friend_user_num
print("10. friend_user_num")
print("  nulls:", uf["friend_user_num"].isna().sum())
print("  min:", uf["friend_user_num"].min(), "max:", uf["friend_user_num"].max())
print()

# 11. friend_user_num_range
print("11. friend_user_num_range")
print(uf["friend_user_num_range"].value_counts(dropna=False).to_string())
print("  nulls:", uf["friend_user_num_range"].isna().sum())
print()

# 12. register_days
print("12. register_days")
print("  nulls:", uf["register_days"].isna().sum())
print("  min:", uf["register_days"].min(), "max:", uf["register_days"].max())
print("  ==0 count:", (uf["register_days"] == 0).sum())
print()

# 13. register_days_range
print("13. register_days_range")
print(uf["register_days_range"].value_counts(dropna=False).to_string())
print("  nulls:", uf["register_days_range"].isna().sum())
print('  "8-14" count:', (uf["register_days_range"] == "8-14").sum())
print()

# 14. onehot_feat0 - 17
oneh = [c for c in uf.columns if c.startswith("onehot_feat")]
print("14. onehot_feat0 - 17")
miss = uf[oneh].isna().sum()
print(miss.to_string())
print("  rows w/ missing onehot:", uf[oneh].isna().any(axis=1).sum())
print()

# Cross checks
print("=== Cross checks ===")
print("fans_user_num_range where fans_user_num==0:")
print(uf.loc[uf["fans_user_num"] == 0, "fans_user_num_range"].value_counts(dropna=False).to_string())
print()
print("follow_user_num where follow_user_num_range==\"0\":")
print(uf.loc[uf["follow_user_num_range"] == "0", "follow_user_num"].describe().to_string())
print()
print("friend_user_num where friend_user_num_range==\"0\":")
print(uf.loc[uf["friend_user_num_range"] == "0", "friend_user_num"].describe().to_string())

