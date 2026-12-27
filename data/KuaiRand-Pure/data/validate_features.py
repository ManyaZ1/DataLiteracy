import pandas as pd, numpy as np
BASE = r"C:\Users\manya\Documents\GitHub\DataLiteracy\data\KuaiRand-Pure\data"
uf = pd.read_csv(BASE + "/user_features_pure.csv")
vb = pd.read_csv(BASE + "/video_features_basic_pure.csv")
vs = pd.read_csv(BASE + "/video_features_statistic_pure.csv")
log = pd.read_csv(BASE + "/log_random_4_22_to_5_08_pure.csv", nrows=200000)
# first data wrangling test
print("USER FEATURES shape", uf.shape)
print("duplicate user_id", uf.duplicated("user_id").sum())
print("\nuser_active_degree:\n", uf["user_active_degree"].value_counts())
print("\nregister_days_range:\n", uf["register_days_range"].value_counts())
print("\nis_live_streamer:\n", uf["is_live_streamer"].value_counts())
print("\nonehot missing:\n", uf[[c for c in uf.columns if c.startswith("onehot_feat")]].isna().sum())
print("rows w/ missing onehot:", uf[[c for c in uf.columns if c.startswith("onehot_feat")]].isna().any(axis=1).sum())
print("register_days==0:", (uf["register_days"]==0).sum())
# are all is_lowactive_period = 0?
print("is_lowactive_period==0:", (uf["is_lowactive_period"]==0).sum())
# how many rows
print("rows:", uf.shape[0])

print("\nVIDEO BASIC shape", vb.shape)
print("dup video_id", vb.duplicated("video_id").sum())
print("video_type:\n", vb["video_type"].value_counts())
print("upload_type:\n", vb["upload_type"].value_counts())
print("visible_status:\n", vb["visible_status"].value_counts())
print("duration==0:", (vb["video_duration"]==0).sum())
print("width==0:", (vb["server_width"]==0).sum(), "height==0:", (vb["server_height"]==0).sum())
print("tag na:", vb["tag"].isna().sum())

print("\nVIDEO STAT shape", vs.shape)
print("dup video_id", vs.duplicated("video_id").sum())
for a,b in [("show_cnt","play_cnt"),("play_cnt","like_cnt"),("play_cnt","comment_cnt"),("play_cnt","follow_cnt"),("play_cnt","share_cnt"),("like_cnt","click_like_cnt")]:
    print(f"{b}>{a}:", (vs[b]>vs[a]).sum())
num = vs.select_dtypes(include=[np.number])
neg = (num<0).sum(); print("neg cols:\n", neg[neg>0])

print("\nLOG shape", log.shape, "cols", list(log.columns))
print("duration==0:", (log["duration_ms"]==0).sum())
ratio = log["play_time_ms"]/log["duration_ms"].replace(0,np.nan)
print("ratio>3:", (ratio>3).sum(), "ratio>1:", (ratio>1).sum())
print("users not in uf:", (~log["user_id"].isin(uf["user_id"])).sum())
print("videos not in basic:", (~log["video_id"].isin(vb["video_id"])).sum())
print("videos not in stat:", (~log["video_id"].isin(vs["video_id"])).sum())


# Using `validate_features.py`
# ```python
# conda activate datalit
# cd data\KuaiRand-Pure
# python data\validate_features.py
# ```
# we get:
# ```
# USER FEATURES shape (27285, 31)
# duplicate user_id 0

# user_active_degree:
#  user_active_degree
# full_active          17959
# high_active           6158
# middle_active         2133
# 2_14_day_new           635
# low_active             300
# single_low_active       68
# 30day_retention         15
# day_new                 11
# UNKNOWN                  6
# Name: count, dtype: int64

# register_days_range:
#  register_days_range
# 730+       20063
# 366-730     3475
# 181-365     1778
# 91-180      1048
# 61-90        394
# 31-60        381
# 15-30        145
# 8-14           1
# Name: count, dtype: int64

# is_live_streamer:
#  is_live_streamer
# -124    21127
#  1       6158
# Name: count, dtype: int64

# onehot missing:
#  onehot_feat0       0
# onehot_feat1       0
# onehot_feat2       0
# onehot_feat3       0
# onehot_feat4     874
# onehot_feat5       0
# onehot_feat6       0
# onehot_feat7       0
# onehot_feat8       0
# onehot_feat9       0
# onehot_feat10      0
# onehot_feat11      0
# onehot_feat12    714
# onehot_feat13    714
# onehot_feat14    714
# onehot_feat15    714
# onehot_feat16    714
# onehot_feat17    714
# dtype: int64
# rows w/ missing onehot: 1563
# register_days==0: 0

# VIDEO BASIC shape (7583, 12)
# dup video_id 0
# video_type:
#  video_type
# NORMAL     7506
# AD           76
# UNKNOWN       1
# Name: count, dtype: int64
# upload_type:
#  upload_type
# LongImport           2925
# Web                  2416
# ShortImport           917
# Kmovie                879
# LongPicture           143
# UNKNOWN                80
# PictureSet             73
# LongCamera             64
# ShortCamera            43
# ShareFromOtherApp      29
# FollowShoot            10
# AiCutVideo              2
# PhotoCopy               1
# LipsSync                1
# Name: count, dtype: int64
# visible_status:
#  visible_status
# 0.0    7583
# Name: count, dtype: int64
# duration==0: 0
# width==0: 0 height==0: 0
# tag na: 96

# VIDEO STAT shape (7583, 52)
# dup video_id 0
# play_cnt>show_cnt: 247
# like_cnt>play_cnt: 0
# comment_cnt>play_cnt: 0
# follow_cnt>play_cnt: 0
# share_cnt>play_cnt: 0
# click_like_cnt>like_cnt: 0
# neg cols:
#  Series([], dtype: int64)

# LOG shape (200000, 19) cols ['user_id', 'video_id', 'date', 'hourmin', 'time_ms', 'is_click', 'is_like', 'is_follow', 'is_comment', 'is_forward', 'is_hate', 'long_view', 'play_time_ms', 'duration_ms', 'profile_stay_time', 'comment_stay_time', 'is_profile_enter', 'is_rand', 'tab']
# duration==0: 6232
# ratio>3: 238 ratio>1: 6407
# users not in uf: 0
# videos not in basic: 0
# videos not in stat: 0
# ```