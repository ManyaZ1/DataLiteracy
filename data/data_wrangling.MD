# Features csv files
- `user_features_pure.csv`
- `video_features_statistic_pure.csv`
- `video_features_statistic_pure.csv`
---
- [✓] OK
- [~] problem to take into account
- [x] unusable data

**Tldr version**
--
`user_features_pure.csv`:
- user_active_degree has unexpected categories (single_low_active, 30day_retention,
day_new, unkown):
 UNKNOWN excluded (too sparse),  single_low_active merged into low_active, 30day_retention + day_new → merge into 2_14_day_new as a generic new_user category?
**Actual statistics:**
```
full_active          17959
high_active           6158
middle_active         2133
2_14_day_new           635
low_active             300
single_low_active       68
30day_retention         15
day_new                 11
UNKNOWN                  6
```

- register_days_range "8-14" count = 1 (too sparse, exclude per README)

`video_features_basic_pure.csv`:
- video_duration [~] 239 nulls; min 5000 max 1177720 ms 
- in `log_random_4_22_to_5_08_pure.csv` duration_ms == 0: 6232 
- music_type [~] 203 nulls, 5 unique values {9, 4, 8, 7, 11}
- tag [~] 96 missing — handle as missing/unknown, 110 unique
- video_type: UNKNOWN (1) — review/exclude.
---
Breakdown per file:
--
## user_features_pure.csv
- user_id [✓] No duplicate user id (27285 rows, 0 nulls)
- user_active_degree [~] *unexpected categories: single_low_active(68), 30day_retention(15), day_new(11), UNKNOWN(6) beyond README's 5 groups*
- is_lowactive_period [x] *all 0 (27285/27285)*
- is_live_streamer [x] *is_live_streamer = -124 for 21127 rows (NaN sentinel), 1 = 6158*
- is_video_author [✓] *values {0,1}, 0 nulls (1: 22276, 0: 5009)*
- follow_user_num [✓] *0 nulls, range 0-5003*
- follow_user_num_range [✓] *8 labels, 0 nulls: 500+, (10,50], (250,500], (50,100], (150,250], (100,150], (0,10], 0*
- fans_user_num [✓] *0 nulls, range 0-1986249*
- fans_user_num_range [~] *fans_user_num_range = "0" (string) for 1157 rows == fans_user_num==0 count; label "0" inconsistent with range format*
- friend_user_num [✓] *0 nulls, range 0-4995*
- friend_user_num_range [✓] *7 labels, 0 nulls: [5,30), [1,5), 0, 250+, [30,60), [60,120), [120,250)*
- register_days [✓] *0 nulls, range 14-3624, register_days==0: 0*
- register_days_range [~] *"8-14" count = 1 (too sparse, exclude per README)*
- onehot_feat0 - 17 [x] *columns with empty values: onehot_feat4=874, onehot_feat12-17=714 each, 1563 rows w/ missing onehot*



### user_active_degree
Unexpected categories beyond the README's 5 groups 
**(high_active, full_active, middle_active, low_active, 2_14_day_new):**
- single_low_active (68), 
- 30day_retention (15), 
- day_new (11), 
- UNKNOWN (6)
```
user_active_degree:
 user_active_degree
full_active          17959
high_active           6158
middle_active         2133
2_14_day_new           635
low_active             300
single_low_active       68
30day_retention         15
day_new                 11
UNKNOWN                  6
Name: count, dtype: int64
```
| Category | Meaning (Inferred) | User Count | Percentage |
|----------|---------------------|------------|------------|
| `single_low_active` | Single low-activity user (possibly a user who was only briefly active once) | 68 | 0.2% |
| `30day_retention` | 30-day retention user (new user who remained active after 30 days) | 15 | 0.1% |
| `day_new` | New user of the day (registered/active on the same day) | 11 | 0.0% |
| `2_14_day_new` | New user within 2–14 days | 635 | 2.3% |
These categories are also mentioned by a 3rd party app [dataset](https://networks.skewed.de/net/kuairand#1)

**Decision**: 
- UNKNOWN excluded (too sparse). 
- single_low_active merged into low_active?
- 30day_retention + day_new → merge into 2_14_day_new (or a generic new_user category)?

### register_days_range
- 8-14 tenure: 1 user — excluded (too sparse, per README).
- 730+ dominates (20063 users) — long-standing users.
register_days ranges include 730+ and 8-14/15-30/etc. — README says to exclude 8-14 tenure (1 user) and UNKNOWN activity (6 users).
```
register_days_range:
 register_days_range
730+       20063
366-730     3475
181-365     1778
91-180      1048
61-90        394
31-60        381
15-30        145
8-14           1
Name: count, dtype: int64
```
---


## 2 video_features_basic_pure.csv
- video_id [✓] 0 duplicates, 0 nulls (7583 videos)
- author_id [✓] 0 nulls, 6510 unique authors
- video_type [~] UNKNOWN (1) — review/exclude (NORMAL 7506, AD 76, UNKNOWN 1)
- upload_dt [✓] 0 nulls, range 2022-04-09 to 2022-04-11
- upload_type [~] UNKNOWN (80), plus picture types (LongPicture 143, PictureSet 73); 15 labels, 0 nulls
- visible_status [✓] all 0.0 — no hidden videos leaked
- **video_duration** [~] 239 nulls; min 5000 max 1177720 ms; duration==0: 0
- server_width [✓] 0 nulls, no zeros, range 270-2400
- server_height [✓] 0 nulls, no zeros, range 448-2400
- music_id [✓] 0 nulls, 7202 unique
- music_type [~] 203 nulls, 5 unique values {9, 4, 8, 7, 11}
- tag [~] 96 missing — handle as missing/unknown, 110 unique

- video_type: UNKNOWN (1) — review/exclude.
- upload_type: UNKNOWN (80), plus picture types (LongPicture 143, PictureSet 73) — analog to duration=0 pictures; flagged for separate reporting.
- visible_status: all 0.0 — no hidden videos leaked.
- duration==0: 0 in basic file, but 6232 in logs — handle in log wrangling. video_duration has 239 nulls.
- tag: 96 missing — handle as missing/unknown.
- server_width/height: no zeros.
- Cross-file coverage: 0 missing users/videos in logs vs basic — good.






## 3 video_features_statistic_pure.csv
- video_id [✓] 0 duplicates, 0 nulls
- counts [✓] 0 nulls
- show_cnt [✓] 0 nulls
- show_user_num [✓] 0 nulls
- play_cnt [✓] 0 nulls
- play_user_num [✓] 0 nulls
- play_duration [✓] 0 nulls
- complete_play_cnt [✓] 0 nulls
- complete_play_user_num [✓] 0 nulls
- valid_play_cnt [✓] 0 nulls
- valid_play_user_num [✓] 0 nulls
- long_time_play_cnt [✓] 0 nulls
- long_time_play_user_num [✓] 0 nulls
- short_time_play_cnt [✓] 0 nulls
- short_time_play_user_num [✓] 0 nulls
- play_progress [✓] 0 nulls
- comment_stay_duration [✓] 0 nulls
- like_cnt [✓] 0 nulls
- like_user_num [✓] 0 nulls
- click_like_cnt [✓] 0 nulls
- double_click_cnt [✓] 0 nulls
- cancel_like_cnt [✓] 0 nulls
- cancel_like_user_num [✓] 0 nulls
- comment_cnt [✓] 0 nulls
- comment_user_num [✓] 0 nulls
- direct_comment_cnt [✓] 0 nulls
- reply_comment_cnt [✓] 0 nulls
- delete_comment_cnt [✓] 0 nulls
- delete_comment_user_num [✓] 0 nulls
- comment_like_cnt [✓] 0 nulls
- comment_like_user_num [✓] 0 nulls
- follow_cnt [✓] 0 nulls
- follow_user_num [✓] 0 nulls
- cancel_follow_cnt [✓] 0 nulls
- cancel_follow_user_num [✓] 0 nulls
- share_cnt [✓] 0 nulls
- share_user_num [✓] 0 nulls
- download_cnt [✓] 0 nulls
- download_user_num [✓] 0 nulls
- report_cnt [✓] 0 nulls
- report_user_num [✓] 0 nulls
- reduce_similar_cnt [✓] 0 nulls
- reduce_similar_user_num [✓] 0 nulls
- collect_cnt [✓] 0 nulls
- collect_user_num [✓] 0 nulls
- cancel_collect_cnt [✓] 0 nulls
- cancel_collect_user_num [✓] 0 nulls
- direct_comment_user_num [✓] 0 nulls
- reply_comment_user_num [✓] 0 nulls
- share_all_cnt [✓] 0 nulls
- share_all_user_num [✓] 0 nulls
- outsite_share_all_cnt [✓] 0 nulls

- play_cnt > show_cnt: 247 rows — funnel consistency violation; investigate.
- like_cnt/comment_cnt/follow_cnt/share_cnt <= play_cnt: OK.
- click_like_cnt <= like_cnt: OK.
- No negative values.
- No nulls in any column.
- Cross-file coverage: 0 missing videos in stat vs logs — good.

### logs (log_random_*)
- duration_ms == 0: 6232 rows — excluded (ratio undefined; likely images/GIFs), reported separately.
- watch_ratio > 3: 238 rows — capped at 3 per README.
- watch_ratio > 1: 6407 rows — high engagement, valid.
- Cross-file coverage: 0 missing users/videos — good.

