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

### Question 1.a
- H1a: P(like) increases with watch ratio. 
- H1b: P(hate) decreases with watch ratio. （less dislike data more like data）

**Proposed methodolgy**: Use linear regression to see if w1 > 0

 P(like) = w_0 + w_1 *  watch_ratio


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
