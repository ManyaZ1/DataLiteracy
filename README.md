# DATA LITERACY PROJECT : kuairand-discordance

## repo structure
``` 
├── README.md              
├── requirements.txt       
├── .gitignore  
├── data/
│   ├── README.md          # where the files come from, the md5, how to download
│   └──KuaiRand-Pure/data  # raw data (NOT committed)         
```
[URL](https://github.com/ManyaZ1/DataLiteracy)
**Background**
Short-video recommender systems rely on observable behavioral signals, such as watch time, likes, comments, shares, and follows, as proxies for user preferences. Among these signals, likes and hate are explicit feedback, while others are latent behavioral signals. However, engagement—defined as behavioral involvement with content—does not necessarily indicate positive preference. Previous studies have investigated associations between multiple feedback signals (Zhao et al., 2023) and shown that high engagement can coexist with explicit negative feedback (De Toni et al., 2025). Building on these findings, our project addresses a complementary question: whether deviations from dominant associations between engagement and explicit feedback represent random variation or systematic behavioral heterogeneity.

We define **signal discordance** as a departure from an established behavioral association, such as substantial viewing engagement accompanied by explicit negative feedback. Rather than focusing only on aggregate correlations, we investigate whether such discordance is statistically meaningful, whether particular user or content subgroups exhibit significantly weaker or reversed associations, and whether these patterns persist under randomized exposure. This distinction matters because systematic discordance may contain meaningful information about user behavior that would otherwise be overlooked or treated as noise in recommendation systems.

**Dataset:** 
We use KuaiRand-Pure (Gao et al., 2022; https://zenodo.org/records/10439422), the smallest version of a dataset collected by Kuaishou and academic researchers to address exposure bias. It contains 27,285 users, 1,436,609 standard recommendation interactions, and 1,186,059 randomized-exposure interactions collected in April–May 2022, with 12 feedback signals per interaction. Bots and users receiving fewer than ten randomized exposures were excluded, potentially overrepresenting active users, while individual inclusion probabilities remain unknown. Standard recommendation may select content based on factors associated with both engagement and preference, potentially distorting their observed relationships. Randomized exposure partially mitigates this bias. Unexposed user–video pairs are absent from the logs, and zero-valued binary feedback indicates no recorded action rather than an absence of underlying preference. We will examine missing values, unknown metadata, and feedback sparsity before analysis.

## General question
To what extent does watch ratio reflect users’ explicit preferences in short-video recommendation, and under what conditions do engagement and explicit feedback diverge?
## Definitions
- **Watch ratio** = play_time_ms / duration_ms
- **Exclusions**: duration = 0 (ratio undefined; likely images/GIFs, reported separately);
  anonymised company feature (not interpretable). not reasonable outliers.

## RQ1: Does watch ratio reflect preference?

### Question 1.a — Watch Ratio and Positive Feedback

**Research Question:** Is a higher watch ratio associated with a higher probability of receiving a like?

**Variables:**

- Yᵢ: Binary indicator of whether the user liked the video (`is_like`).
- Wᵢ: Watch ratio (`play_time_ms / duration_ms`).
- pᵢ = P(Yᵢ = 1 | Wᵢ = wᵢ): Conditional probability of receiving a like.

**Model:** Binary logistic regression

- Yᵢ | Wᵢ = wᵢ ~ Bernoulli(pᵢ)
- log(pᵢ / (1 − pᵢ)) = β₀ + β₁wᵢ

**Hypotheses:**

- H₀: β₁ ≤ 0 — No positive association. H₁: β₁ > 0 — Positive association.

**Test Statistic:** One-sided Wald test (α = 0.05). Z = β̂₁ / SE(β̂₁)

**Interpretation:**

- If p-value < 0.05, reject H₀. Higher watch ratios are significantly positively associated with the probability of liking a video.
- Otherwise, fail to reject H₀. There is insufficient evidence to support a positive association.


### Question 1.b — Watch Ratio and Negative Feedback

**Research Question:** Is a higher watch ratio associated with a lower probability of receiving negative feedback?

**Variables:**

- Yᵢ: Binary indicator of whether the user provided negative feedback (`is_hate`).
- Wᵢ: Watch ratio (`play_time_ms / duration_ms`).
- pᵢ = P(Yᵢ = 1 | Wᵢ = wᵢ): Conditional probability of receiving negative feedback.

**Model:** Binary logistic regression

- Yᵢ | Wᵢ = wᵢ ~ Bernoulli(pᵢ)  log(pᵢ / (1 − pᵢ)) = β₀ + β₁wᵢ

**Hypotheses:**

- H₀: β₁ ≥ 0 — No negative association. H₁: β₁ < 0 — Negative association.

**Test Statistic:** One-sided Wald test (α = 0.05). Z = β̂₁ / SE(β̂₁)

**Interpretation:**

- If p-value < 0.05, reject H₀. Higher watch ratios are significantly negatively associated with the probability of receiving negative feedback.
- Otherwise, fail to reject H₀. There is insufficient evidence to support a negative association.
  
### subquestions
- At comparable watch ratios, is longer absolute watch time associated with a higher probability of user feedback? 
- Does higher engagement reflect stronger preference or a greater tendency to provide feedback?
Is the increase in negative feedback at high watch ratios accompanied by a change in the balance between positive and negative feedback, or by an overall increase in feedback activity?
## RQ2:
### Shared setup for RQ2a and RQ2b

We study two types of inconsistency separately:

- **Type A:** High viewing, but negative feedback. - **Type B:** Low viewing, but positive feedback.

We do not combine them into a single inconsistency rate, because the combined rate can depend on the mix of High-watch and Low-watch records across categories.

Temporary thresholds:

- **High:** Watch ratio >= 80% - **Low:** Watch ratio <= 20%

Watch ratio means the actual proportion watched, not a percentile. The final thresholds should be chosen based on the data distribution. The High and Low groups do not need to have equal sample sizes.

---

## RQ2a: Which video categories are more likely to show Type A inconsistency?

**Research Question:** Which video categories are more likely to receive negative feedback under high watch ratio?

**Variables:**

- Yᵢ: Binary indicator of whether the record has negative feedback (`is_hate`).
- Cᵢ: 1st-level Video category.
- Wᵢ: Watch ratio (`play_time_ms / duration_ms`).
- Analysis sample: records with High watch ratio, Wᵢ >= 0.8.
- pᵢ = P(Yᵢ = 1 | Cᵢ, Wᵢ >= 0.8): Conditional probability of negative feedback under high watch ratio.
- Type A rate for a category: number of High and Hate records in the category / number of High records in the category.

**Model:** Binary logistic regression

- Yᵢ | Cᵢ, Wᵢ >= 0.8 ~ Bernoulli(pᵢ)
- logit(pᵢ) = β₀ + β₁I(Category = 1) + ... + β_K I(Category = K)

One category is used as the reference category and is omitted from the model.

**Hypotheses:** For each non-reference category k:

- H₀: β_k = 0 — No difference from the reference category.
- H₁: β_k ≠ 0 — The category differs from the reference category.

**Test Statistic:** Wald test for each category coefficient, with α = 0.05 after multiple testing correction. Z = β̂_k / SE(β̂_k). Standard errors should account for repeated observations at the user and video levels where appropriate.

**Interpretation:**

- If p-value < 0.05 after correction, reject H₀. The category differs from the reference category in Type A inconsistency rate.
- A positive coefficient means the category is more likely to show Type A inconsistency than the reference category.
- A negative coefficient means the category is less likely to show Type A inconsistency than the reference category.
- Otherwise, fail to reject H₀. There is insufficient evidence of a difference.

---

## RQ2b: Which video categories are more likely to show Type B inconsistency?

**Research Question:** Which video categories are more likely to receive positive feedback under low watch ratio?

**Variables:**

- Yᵢ: Binary indicator of whether the record has positive feedback (`is_like`).
- Cᵢ: Video category.
- Wᵢ: Watch ratio (`play_time_ms / duration_ms`).
- Analysis sample: records with Low watch ratio, Wᵢ <= 0.2.
- pᵢ = P(Yᵢ = 1 | Cᵢ, Wᵢ <= 0.2): Conditional probability of positive feedback under low watch ratio.
- Type B rate for a category: number of Low and Like records in the category / number of Low records in the category.

**Model:** Binary logistic regression

- Yᵢ | Cᵢ, Wᵢ <= 0.2 ~ Bernoulli(pᵢ)
- logit(pᵢ) = α₀ + α₁I(Category = 1) + ... + α_K I(Category = K)

One category is used as the reference category and is omitted from the model.

**Hypotheses:** For each non-reference category k:

- H₀: α_k = 0 — No difference from the reference category.
- H₁: α_k ≠ 0 — The category differs from the reference category.

**Test Statistic:** Wald test for each category coefficient, with α = 0.05 after multiple testing correction. Z = α̂_k / SE(α̂_k). Standard errors should account for repeated observations at the user and video levels where appropriate.

**Interpretation:**

- If p-value < 0.05 after correction, reject H₀. The category differs from the reference category in Type B inconsistency rate.
- A positive coefficient means the category is more likely to show Type B inconsistency than the reference category.
- A negative coefficient means the category is less likely to show Type B inconsistency than the reference category.
- Otherwise, fail to reject H₀. There is insufficient evidence of a difference.


## RQ3: User Characteristics

**Research Question:** How does the relationship between watch ratio and explicit user feedback vary across different user groups?
- Does this relationship differ between highly active and less active users?
- Does this relationship differ between newly registered and long-standing users?

**Variables:**

- $Y_i$: Binary indicator of whether the user liked the video (`is_like`).
- $W_i$: Watch ratio (`play_time_ms / duration_ms`, capped at 3, modeled with a spline $f(\cdot)$).
- $G_i$: Categorical user-group indicator — activity degree (`high_active`, `full_active`, `middle_active`, `low_active`, `2_14_day_new`) or registration tenure (`15-30`, `31-60`, `61-90`, `91-180`, `181-365`, `366-730`, `730+`); reference category omitted.
- $D_i$: Video duration, entered as $\log(\text{duration\_ms})$.
- $p_i = P(Y_i = 1 \mid W_i, G_i, D_i)$.

**Model:** Clustered logistic regression with spline and group-specific spline deviations

- $Y_i \mid W_i, G_i, D_i \sim \text{Bernoulli}(p_i)$
- $\text{logit}(p_i) = \beta_0 + f(W_i) + \gamma_{G_i} + \delta_{G_i} f(W_i) + \beta_d \log(D_i)$
- Standard errors clustered by `user_id` (fallback: mixed-effects logistic with user random intercept $\alpha_{u(i)} \sim \mathcal{N}(0, \sigma_u^2)$).

**Hypotheses (tested jointly, separately for activity and tenure):**

- $H_0: \delta_G = 0$ for all groups — watch-ratio slopes are equal across user groups (no moderation).
- $H_1: \delta_G \neq 0$ for at least one group — at least one user group has a different watch-ratio slope.

**Test Statistic:** Multi-df Wald test (or LRT under the mixed model) on the watch-ratio-by-group terms, $\alpha = 0.05$. If $H_0$ rejected, pairwise slope contrasts with Benjamini–Hochberg correction.

**Interpretation:**

- If p-value < 0.05, reject $H_0$. The watch-ratio–like relationship differs significantly across user groups; report adjusted pairwise contrasts and predicted probability curves at fixed $W$ bins.
- Otherwise, fail to reject $H_0$. Insufficient evidence of user-group moderation.

**Exclusions:** `UNKNOWN` activity (6 users) and `8-14` tenure (1 user) are excluded as too sparse. All seven tenure groups and five activity groups pass a stability screen of ≥100 users and ≥30 likes.

**What would prove us wrong:** We would treat moderation as unsupported if the joint spline test fails to reject $H_0$ at $\alpha = 0.05$ for both activity and tenure and the group-specific deviations are small with narrow confidence intervals. We would treat the question as not answerable if groups fall below the stability screen or both model specifications fail to converge — in which case we report the failure rather than reinterpreting a non-significant linear interaction as evidence of no effect.


## RQ4: Exposure Mechanisms (optional)
How does the relationship between watch ratio and explicit user feedback differ between randomly exposed and algorithmically recommended videos? [rand vs standard dataset]
Are high watch ratios associated with different probabilities of negative feedback under the two exposure mechanisms?
Do these differences vary across user groups and video categories?

## TODO:
1. Data wrangling and cleaning
2. Documentation: Keep a record of data preparation, methodological decisions,
and analysis steps. This will support your report and make the work easier to
review.
