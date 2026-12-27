import pandas as pd, numpy as np
BASE = r"C:\Users\manya\Documents\GitHub\DataLiteracy\data\KuaiRand-Pure\data"
uf = pd.read_csv(BASE + "/user_features_pure.csv")
vb = pd.read_csv(BASE + "/video_features_basic_pure.csv")
vs = pd.read_csv(BASE + "/video_features_statistic_pure.csv")
log = pd.read_csv(BASE + "/log_random_4_22_to_5_08_pure.csv", nrows=200000)

print("USER FEATURES shape", uf.shape)
print("duplicate user_id", uf.duplicated("user_id").sum())
print("\nuser_active_degree:\n", uf["user_active_degree"].value_counts())
print("\nregister_days_range:\n", uf["register_days_range"].value_counts())
print("\nis_live_streamer:\n", uf["is_live_streamer"].value_counts())
print("\nonehot missing:\n", uf[[c for c in uf.columns if c.startswith("onehot_feat")]].isna().sum())
print("rows w/ missing onehot:", uf[[c for c in uf.columns if c.startswith("onehot_feat")]].isna().any(axis=1).sum())
print("register_days==0:", (uf["register_days"]==0).sum())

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
