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

**Dataset used:** [kuairand](https://kuairand.com/)

## General question
How well does watch behaviour reflect what users actually like, and does this depend on the user, the video, and how the video was shown to them

## Definitions
- **Watch ratio** = play_time_ms / duration_ms; values > 1 (replays) kept in a separate ">100%" bin.
- **Duration adjustment**: log(duration) as covariate; robustness check with duration-stratified bins.
- **Positive feedback**: is_like [add other columns if used]. **Negative feedback**: is_hate.
- **Exclusions**: duration = 0 (ratio undefined; likely images/GIFs, reported separately);
  anonymised company feature (not interpretable).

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

## RQ2: Can video characteristics explain this relationship?
Does this relationship remain the same across video category types?
- Does a higher watch ratio carry the same implications for short and long videos?
- Are certain video categories more likely to exhibit high watch ratios alongside negative feedback?


## RQ3: User Characteristics
How does the relationship between watch ratio and explicit user feedback vary across different user groups?
- Does this relationship differ between newly registered and long-standing users?
- Does this relationship differ between highly active and less active users?
- Do different user groups exhibit distinct engagement patterns when interacting with certain types of videos?

## RQ4: Exposure Mechanisms
How does the relationship between watch ratio and explicit user feedback differ between randomly exposed and algorithmically recommended videos? [rand vs standard dataset]
Are high watch ratios associated with different probabilities of negative feedback under the two exposure mechanisms?
Do these differences vary across user groups and video categories?

## TODO:
1. Data wrangling and cleaning
2. Documentation: Keep a record of data preparation, methodological decisions,
and analysis steps. This will support your report and make the work easier to
review.
