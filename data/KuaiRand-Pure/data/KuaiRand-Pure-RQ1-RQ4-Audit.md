# KuaiRand-Pure | Data audit for RQ1–RQ4

**Research question.** To what extent does watch ratio reflect explicit preferences in short-video recommendation, and under what conditions do viewing and explicit feedback diverge?

The observable outcomes are recorded likes and negative feedback. A zero on either indicator means no recorded action of that kind. The logs do not reveal a user's underlying preference, the order of the actions within a row, or the time at which a preference formed.

## Analysis definitions and denominators

|Question|Population and outcome|What the audit must establish|
|---|---|---|
|RQ1a and RQ1b|Probability of a like and probability of negative feedback, each conditional on watch ratio|What counts as viewing, whether the association is nonlinear, and how repeated users and videos affect uncertainty|
|RQ1 follow-ups|Feedback frequency and the balance of positive and negative responses at comparable ratios|How to handle double flags, the cap, and the relationship between time and length|
|RQ2a, Type A|Negative feedback among high-watch rows in each first-level category|Category coverage and the number of negative events, users and videos in each category|
|RQ2b, Type B|Likes among low-watch rows in each first-level category|Whether zero playback, a click filter or duplicates change the low-watch denominator|
|RQ3|Differences in the watch-ratio–like curve by activity or registration tenure|Meaning of the groups, support for the interaction, and timing of user features|
|RQ4, optional|Differences in feedback curves between contemporaneous standard and random exposures|Comparable interfaces, dates, candidate availability and overlapping populations|

**Project rules.** Let T = `play_time_ms` and L = `duration_ms`. Exclude L = 0 from ratio calculations and report those records separately. Keep the uncapped ratio `W_raw = T/L` and analyze `W = min(W_raw, 3)`. Exclude anonymized company features as columns. Keep the rows of users whose anonymous features are missing. No further numeric outlier cutoff has been specified.

**Working sample used for checks.** The tables distinguish all scenes with L > 0 from a proposed common-interface sample with `tab=1` and L > 0. S2 and R cover the same dates. Their combined sample is used below to check subgroup sizes. This is a diagnostic choice, not a decision to pool the two sources in every model. S1 remains available for separate historical analysis. All counts precede category matching and any model-specific exclusions unless stated otherwise.

**Thresholds.** High means W ≥ 0.8 and low means W ≤ 0.2. These are ratios, not percentiles. Values above 1 are possible, so W measures recorded playback relative to length and cannot establish which distinct parts were watched. Capping at 3 leaves Type A and Type B membership unchanged. Keep high and low denominators separate. Select final cutoffs before comparing category outcomes and report sensitivity to nearby cutoffs.

## 1. User features — `user_features_pure.csv`

The table contains 27,285 unique user IDs. Every log user matches. Use a many-to-one left join and verify that the row count stays unchanged. Apply each group exclusion only to the analysis using that group.

|Finding|Possible explanation or limit|Handling for RQ3|
|---|---|---|
|The activity field `user_active_degree` has nine observed levels. The five proposed groups omit `single_low_active` (68 users), `30day_retention` (15), `day_new` (11) and `UNKNOWN` (6) in the full user table.|The labels may combine activity and lifecycle states. Their ordering is undocumented.|If retaining five groups, document all four omitted levels, not just UNKNOWN. Do not silently merge the three named levels. Keep these users eligible for tenure and other analyses.|
|The median registration days for `2_14_day_new`, `day_new` and `30day_retention` are 1,045, 953 and 996. Their minima are 17, 26 and 82 days.|Activity may refer to another business event or a different snapshot date.|Treat `2_14_day_new` as a nominal platform label. Use `register_days` or `register_days_range` for account age. Do not describe that activity group as accounts registered 2–14 days ago.|
|One account is in `8-14` and has 14 registered days. The `730+` group begins at 731 days and contains 20,063 accounts in the full table.|The first group is sparse. Its value is internally consistent.|For the seven-group test, exclude the one account from the tenure model only. Retain the original day count and use a separate sensitivity analysis if combining the first two bins.|
|`is_lowactive_period` is always zero, including for the 300 users labeled `low_active`.|The two fields may refer to different definitions or dates.|Use the categorical activity field for the proposed comparison. The constant flag cannot separate users.|
|There is one profile per user and no dated history of activity or tenure.|The profile could reflect behavior during or after the study window.|Describe groups as recorded profile attributes. Do not assign new-user status at the time of each exposure without a confirmed snapshot date.|

### RQ3 stability screen

Counts use S2 and R together, `tab=1` and L > 0. Users are distinct across both files. Likes count rows with `is_like=1`. The final column counts distinct users who liked at least once.

|Grouping|Level|Users|Likes|Users who liked|
|---|---|---:|---:|---:|
|Activity|full_active|17,802|5,513|2,169|
|Activity|high_active|6,099|2,554|948|
|Activity|middle_active|2,104|1,222|430|
|Activity|low_active|293|160|66|
|Activity|2_14_day_new|632|239|97|
|Tenure|15–30|143|93|29|
|Tenure|31–60|372|241|82|
|Tenure|61–90|387|218|74|
|Tenure|91–180|1,032|495|176|
|Tenure|181–365|1,745|1,073|349|
|Tenure|366–730|3,429|1,687|584|
|Tenure|730+|19,915|5,898|2,425|

All twelve proposed groups meet the stated screen of 100 users and 30 likes in this sample. The 15–30 day group has 93 likes from only 29 users. Check the number of contributing users across the watch-ratio range before estimating flexible group curves. Recheck the screen after any additional restriction. A category join is unnecessary for the main RQ3 model.

## 2. Video features — `video_features_basic_pure.csv`

The table contains 7,583 unique videos and 6,510 authors. All log video IDs match. Nonmissing video lengths range from 5,000 to 1,177,720 ms.

|Finding|Why it matters|Handling|
|---|---|---|
|239 videos have missing `video_duration`. They account for every L = 0 row. This includes all 143 LongPicture and 73 PictureSet items and 23 of 917 ShortImport items.|Pictures may have no fixed running time. The 23 ShortImport cases remain unexplained.|Report the picture and ShortImport groups separately. Do not label all 239 as GIFs or replace length with an arbitrary positive number.|
|`tag` is missing on 96 videos. There are 110 distinct nonempty strings, 46 individual codes and 1,791 multi-tag rows.|Taking the first code assumes an undocumented hierarchy. Exploding the field can count one exposure multiple times.|For RQ2 use the official first-level classification below. Keep tag-missing records eligible when an independent category match exists.|
|`video_type` contains 7,506 NORMAL, 76 AD and one UNKNOWN. The unknown video alone contributes 2,205, 13 and 124 raw rows in S1, S2 and R.|Advertising may change viewing behavior and the availability of feedback actions. One video can have substantial exposure weight.|Declare whether the target includes ads. Compare the chosen sample with NORMAL-only results and report changes in Type A and B counts.|
|All videos were uploaded on April 9–11, 2022. The daily counts were 2,832, 3,424 and 1,327.|Video age and study period move together. Older videos may have different standard exposure patterns.|Use contemporaneous dates for RQ4. If combining periods elsewhere, report period-specific results.|
|`visible_status` is always 0. Multiple videos can share one author.|A constant snapshot cannot establish that all items were eligible throughout the intervention. Category results may be driven by a few creators.|Do not infer continuous availability. For categories with few events, count distinct authors alongside videos before generalizing.|

### RQ2 category linkage

The five audited files do not contain the requested first-level category field. The [official supplementary release](https://zenodo.org/records/18159199) supplies `kuairand_video_categories.csv`. The [data dictionary](https://kuairand.com/) describes `final_video_id`, `first_level_category_id`, `first_level_category_name` and a prediction probability.

1. Verify the ID mapping against Pure's `video_id`, check key uniqueness and inspect conflicting labels before joining. Never join by row position.
2. Left join at video level. Confirm the number of log rows is unchanged. Record unmatched videos, unmatched exposure rows and unmatched Type A/B events separately for each source.
3. For each category, report high rows, Type A events, low rows, Type B events, distinct users and videos contributing each event. Document how missing or uncertain classifications enter the analysis.
4. Keep records without categories in RQ1 and RQ3. Category-specific results and the feasibility of category-level Wald tests remain unverified until this linkage is complete.

## 3–5. Interaction files

The three files contain 2,622,668 rows. All 19 fields are populated, the binary indicators contain only 0 and 1, and all observed lengths agree with the basic table when missing lengths are represented by zero. The following counts are independent checks within each file.

|Measure|S1 · earlier standard|S2 · concurrent standard|R · random|
|---|---:|---:|---:|
|Raw rows|1,141,112|295,497|1,186,059|
|Distinct users / videos|26,210 / 7,538|25,877 / 6,618|27,285 / 7,583|
|L = 0, excluded|24,076|4,798|36,920|
|Of those, T > 0|19,929|3,962|36,709|
|L > 0, all scenes|1,117,036|290,699|1,149,139|
|L > 0 and T = 0, all scenes|154,311|29,673|7,712|
|Raw ratio > 1, all scenes|173,807|40,912|38,132|
|Raw ratio > 3, all scenes|4,320|916|1,520|
|Raw ratio > 10, all scenes|202|64|134|
|Maximum raw ratio|58.03|68.31|103.13|
|Surplus exact copies, all raw rows|15,609|6,378|10|
|L > 0 and tab = 1|816,838|219,927|1,141,393|
|Of those, T = 0|9,277|1,391|2,757|
|L > 0 and tab = 1, both like and hate|7|2|8|

### 3. Earlier standard — `log_standard_4_08_to_4_21_pure.csv`

- **Observation window.** Records start April 9 despite the April 8 filename. The earliest candidate upload was April 9. Mark the first day as having no observed rows. Do not estimate a zero response rate for it.
- **Scene composition.** In `tab=0`, 137,684 of 150,013 rows have T = 0. A visible thumbnail can remain unopened. Counting these as short watches could change the meaning of Type B. Keep thumbnail selection separate from autoplay viewing.
- **Study use.** This file contributes 61 Type A and 3,594 Type B rows in the single-column sample. It can support a separate earlier-period analysis. Pooling it into RQ4 would compare different dates and different ages of the same candidate videos.

### 4. Concurrent standard — `log_standard_4_22_to_5_08_pure.csv`

- **Coverage.** From April 22 to May 8, 1,408 users and 965 videos appearing in R have no S2 rows. Standard recommendations need not reach every candidate. A missing exposure provides no feedback observation.
- **Duplicates.** Of 6,378 surplus copies, 6,349 occur in scenes 5 and 6 and 29 in scene 0. Removing exact copies leaves scene 1 unchanged. The all-scene denominator is affected.
- **Rare events.** After restricting to scene 1 and positive length, 181 negative responses come from 115 users. Only 29 meet the high-watch definition, contributed by 17 users. This limits category and exposure interactions even when the number of impressions is large.

### 5. Random — `log_random_4_22_to_5_08_pure.csv`

- **File truncation.** The first 200,000 rows reproduce the earlier counts of 6,232 zero lengths, 6,407 ratios above 1 and 238 above 3. The file is ordered by user ID and the prefix covers only 4,681 users. Verify the full row and user counts after loading, including when reading chunks.
- **Scene coverage.** R includes only scenes 1, 2, 11 and 14, with 1,178,025, 764, 6,755 and 515 rows. Scenes 11 and 14 have no recorded clicks. The absence of scene 0 rules out a comparable main two-column analysis.
- **Eligibility.** The [collection paper](https://doi.org/10.1145/3511808.3557624) describes a minimum of ten random exposures per retained user. Random assignment within the experiment does not ensure the retained users represent all platform users.
- **Item exposure.** The mean is 156.41 random rows per video, with SD 30.83 and range 1–214. There are 116 videos with fewer than ten rows and 249 with fewer than fifty. Independent uniform draws from a permanently available pool would give SD about 12.51. Check daily item availability and filtering before attributing the difference to the assignment process. Do not use the random share of Pure rows as the platform intervention probability.

## Cross-file checks that affect the research questions

### Viewing, feedback and scene definitions

|Issue|Evidence and explanation|Analysis decision|
|---|---|---|
|Different meanings of `is_click`|The [author's response](https://github.com/chongminggao/KuaiRand/issues/3) identifies the two main interfaces by overall frequency. The standard logs support 1 as the main single-column scene and 0 as the main two-column scene. In single-column viewing, the field denotes valid play. A user can react after a short view.|Keep `tab` to define comparable samples. Do not infer the meaning of individual sub-scenes from their rank in R. Do not condition the primary analysis on a click.|
|A click filter removes the outcome under study|In the positive-length single-column sample, 454 of 1,014 S2 Type B likes and 1,663 of 2,496 R Type B likes have `is_click=0`. The same filter would remove 89 of 181 S2 negative responses and 1,004 of 1,309 R negative responses.|Keep these rows. If describing valid plays separately, show their denominators and state that selection depends on viewing behavior.|
|Zero time with valid length|Zero may reflect an instant skip, an unstarted video or missing timing. In S2 and R, 22 and 16 Type B likes occur at T = 0 in scene 1.|For an exposure-based question keep W = 0. For a started-play comparison repeat with T > 0. This changes Type B to 992/124,432 in S2 and 2,480/957,050 in R.|
|Very large ratios|Loops, replays or cumulative timing can produce ratios above 1. The files cannot identify active attention. The cap collapses all raw values ≥ 3 onto one value.|Retain `W_raw` and a flag for values above 3. Use the specified cap in the primary models. Compare with uncapped or restricted-range results for RQ1 and RQ3. Report the rule before inspecting significance.|
|Positive and negative flags on one row|Ten S2/R rows in the single-column sample carry both flags. Eight are low-watch and none are high-watch. The user may have changed their response or events may share an attribution window.|Retain both flags for separate binary outcomes. For feedback balance use a distinct dual-response state or exclude dual flags from the directional denominator, then report their count.|
|Reused users and videos|The same user can respond repeatedly, and the same video can be shown to multiple users. In R, 459 users account for all 1,351 raw negative events. The ten most frequent contributors account for 307.|Report rows, contributing users and videos. Account for user and video dependence in inference. User-only clustering leaves potential within-video correlation. Compare exposure-weighted and user-weighted summaries when heavy users dominate.|

### Exact copies and repeated exposures

Define an exact group using all 19 original fields within a file, before adding row numbers. A group of size k contributes k − 1 surplus rows. A repeated user–video pair at a different time may be a genuine repeat exposure. After removing exact copies, S1 and S2 still have 971 and 515 surplus rows sharing user, video and millisecond with another row but differing elsewhere. Flag these collisions separately.

|File and scene|Rows|Surplus exact copies|Repeated groups|Groups of exactly two|Pairs adjacent in original file|
|---|---:|---:|---:|---:|---:|
|S1 · 5|3,402|1,559|1,557|1,556|1,300|
|S1 · 6|29,671|13,837|13,811|13,789|11,596|
|S2 · 5|767|341|341|341|295|
|S2 · 6|13,114|6,008|5,999|5,994|5,251|
|R · 11|6,755|10|10|10|10|

In standard scenes 5 and 6, 21,680 of 21,708 repeated groups are pairs. Repetition occurs on every observed day in both files. Possible explanations include duplicated logging, export joins or distinct events that lost identifying fields. The public data cannot establish which occurred.

**Effect on RQ2.** Across all scenes with positive length, retaining one copy per exact group changes the Type B numerator and denominator from 4,208/663,488 to 4,168/652,112 in S1, from 1,177/178,990 to 1,157/173,808 in S2 and from 2,509/967,141 to 2,509/967,131 in R. The Type A event counts remain 69, 33 and 45, although standard high-watch denominators change. The scene-1 samples have one surplus copy in S1 and none in S2 or R. Preserve raw rows and report the exact-deduplication comparison if using all scenes.

## RQ1 | Watch ratio, feedback frequency and direction

The following descriptive rates use positive-length scene-1 records. The middle interval is strictly between 0.2 and 0.8. “Any” counts a like or negative response once, including dual flags. “Negative share” is hate-only divided by the sum of hate-only and like-only rows.

|Source and range|Rows|Likes|Negative responses|Like rate|Negative rate|Any rate|Negative share|
|---|---:|---:|---:|---:|---:|---:|---:|
|S2 low|125,823|1,014|116|0.806%|0.092%|0.896%|10.12%|
|S2 middle|44,834|1,156|36|2.578%|0.080%|2.659%|3.02%|
|S2 high|49,270|2,147|29|4.358%|0.059%|4.417%|1.33%|
|R low|959,807|2,496|1,031|0.260%|0.107%|0.367%|29.16%|
|R middle|126,077|1,438|233|1.141%|0.185%|1.324%|13.86%|
|R high|55,509|1,459|45|2.628%|0.081%|2.710%|2.99%|

The random sample illustrates why both follow-ups matter. From low to middle viewing, negative feedback per exposure rises while the negative share among directional responses falls. Feedback becomes more common overall. The high group has a lower negative rate than the middle group. An increase at high ratios should remain a question to test.

1. **Directional tests.** Keep the proposed one-sided Wald tests for positive and negative linear log-odds slopes at α = 0.05 if specified before examining results. Use dependence-aware standard errors. A single slope tests an overall trend and can conceal a rise followed by a decline. Show binned event rates and a spline sensitivity analysis. Label data-informed changes exploratory.
2. **Frequency and direction.** Estimate the probability of either action among all records. Separately estimate the probability of a negative response among records with exactly one directional action. State which denominator is used. A change in the second measure describes the responding subset and cannot by itself identify stronger underlying preference.
3. **Absolute time at comparable ratios.** For positive uncapped ratios, T = W_raw × L. At a fixed ratio, longer viewing necessarily means a longer video. Fit a flexible ratio term with log length, or compare within narrow ratio bands and report the length distribution. Interpret the result as a conditional association involving length. Do not claim to isolate a pure time effect. Treat W = 0 and the capped W = 3 group separately for this check.
4. **Source composition.** If the primary dataset is random only, keep that estimand throughout RQ1. If pooling, show source-specific curves and include source in the model. The relative sizes of the two sources differ sharply across ratio bands.

## RQ2 | Category comparisons

These counts precede the category join. Each cell gives the event count divided by its intended exposure denominator.

|Source|Type A · all scenes|Type B · all scenes|Type A · scene 1|Type B · scene 1|
|---|---:|---:|---:|---:|
|S1|69 / 245,206|4,208 / 663,488|61 / 205,268|3,594 / 437,850|
|S2|33 / 58,458|1,177 / 178,990|29 / 49,270|1,014 / 125,823|
|R|45 / 55,623|2,509 / 967,141|45 / 55,509|2,496 / 959,807|

- **RQ2a.** In concurrent scene 1, just 74 Type A events come from 50 users and 74 distinct videos. The random sample alone has 45 events from 38 users. A category with zero events can cause separation in an ordinary logistic regression. Report its numerator, denominator and uncertainty. Check model convergence and cluster support before using category Wald tests. If unstable, report descriptive results or use a justified sparse-data method with suitable uncertainty estimates.
- **RQ2b.** The same concurrent sample has 3,510 Type B events from 1,758 users. Check coverage per category independently of Type A. Low viewing includes valid zero-time rows. Report the positive-time sensitivity alongside the main rate.
- **Threshold sensitivity.** At high thresholds of 0.7, 0.8 and 0.9, the concurrent scene-1 Type A counts are 92, 74 and 62. Changing the threshold changes the population. Compare rates as well as counts. Apply the same predeclared approach to low thresholds, for example 0.1, 0.2 and 0.3.
- **Inference.** Select a reference category on substantive grounds or exposure volume before inspecting outcome rates. Use K−1 indicators for K categories. State the correction and testing family for each outcome. Show category rates and intervals alongside corrected contrasts. Compare within-source or source-adjusted estimates if categories differ in exposure mix. A duration-adjusted sensitivity check addresses differences in video length across categories.

## RQ3 | Group differences in the probability of a like

Run separate activity and tenure models using the same spline basis across groups. Define D as raw positive duration in milliseconds and use `log(D)` once. Include group main effects, the spline, all group-by-spline interactions and log duration. If pooling sources, account for source as in RQ1.

- Test the interaction terms jointly within each model. Use user-clustered inference as proposed and assess video clustering where feasible. A random-intercept model changes the assumptions and the interpretation of the coefficients. Report it separately if used.
- Keep spline complexity modest in sparse groups, check for separation, and show predicted curves only over supported ranges using a common duration and source distribution. Show uncertainty and contributing user counts.
- If the joint test rejects, apply the proposed Benjamini–Hochberg correction to the specified pairwise comparisons. Report non-rejection as insufficient evidence of differences. The current RQ3 outcome is liking only. Extending the conclusion to negative responses requires a separate analysis.

## RQ4 | Exposure mechanisms (optional)

Restrict the principal source comparison to S2 and R on April 22–May 8, 2022. Use a common interface and keep source labels. Within this sample, the observed negative feedback rate at high watch ratio is **29/49,270 (0.059%) in S2** and **45/55,509 (0.081%) in R**. These are unadjusted sample rates.

|Restriction|S2 rows|R rows|S2 negative events|R negative events|
|---|---:|---:|---:|---:|
|Original concurrent files|295,497|1,186,059|230|1,351|
|Scene 1 only|223,513|1,178,025|184|1,334|
|Scene 1 and positive length|219,927|1,141,393|181|1,309|
|Also require users and videos each present in both samples|219,818|842,250|179|993|

**Common support.** The positive-length scene-1 samples share 24,462 users and 5,681 videos, yet only ten distinct user–video pairs appear in both. The last row restricts the two ID sets separately. Do not present this as matched-pair evidence.

**Intervention and timestamps.** The two concurrent files share 10,984 distinct user–millisecond keys. Adding video ID yields zero exact cross-file matches. A request may contain several positions. Append the two files with a source label. Do not merge on user and timestamp to infer which video would have appeared instead. If using dates for adjustment, retain the source date. Converting Unix milliseconds to UTC+8 gives different dates on 2,716 S2 and 8,627 R rows. Check date-boundary sensitivity. The [timestamp question](https://github.com/chongminggao/KuaiRand/issues/4) remains relevant to interpreting these matches.

**Scope of inference.** Estimate a source-by-watch-ratio interaction and report predicted probabilities with uncertainty. The watch ratio is observed after exposure. Conditioning on high viewing can select different users and videos in each source. Random item insertion alone does not identify a causal effect of the source within that selected subset. With 74 concurrent high-watch negative events before splitting by group or category, report subgroup counts before fitting higher-order interactions.

## Questions that require the data providers

|Question|Decision affected|
|---|---|
|Which user actions set `is_hate`? Are feedback buttons equally available across scenes and sources, and can a row retain an action later undone?|Meaning of explicit negative feedback and dual flags in RQ1–RQ4|
|Does `play_time_ms` count replays, time spent in comments or playback after feedback? Can zero distinguish unstarted plays from missing timing?|Interpretation of high and low viewing, and whether the absolute-time analysis can refer to time before feedback|
|Are first-level predictions available for every Pure video, and how should conflicting category assignments or missing predictions be interpreted?|RQ2 coverage and category membership if the supplementary join reveals gaps|
|At what date were activity and registration fields measured? What do the activity labels involving “new” and “retention” mean?|Validity of activity and account-age comparisons in RQ3|
|Which recommendation positions enter S2 after a random replacement? Can other positions in the same request appear in S2? Was the eligible candidate pool fixed across dates and users, with any per-user repeat limits?|Definition of the standard comparison, exposure overlap and generalizability in RQ4|
|If additional scenes are retained, do identical rows in scenes 5 and 6 represent separate impressions? Which scenes permit comparable playback, like and negative-feedback actions?|Whether all-scene denominators can be combined or deduplicated|

## Verification record

The five original CSV files were checked against the uploaded Pure archive. The event counts use the specified 0.8 and 0.2 thresholds. Neither `long_view` nor click status defines the study outcomes. The category join, fitted regressions, confidence intervals and adjusted hypothesis tests remain pending. The figures above are descriptive checks. No raw file was modified.

