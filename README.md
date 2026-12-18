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

## RQ1: Feedback vs Watch ratio

### Question 1.a: 
Does the probability of getting explicit feedback increase as watch ration increases?
Null Hypothesis: No (we expect rejection)

### Question 1.b:
Does the probability of positive feedback increase as watch ration increases?
Null Hypothesis: No (we expect rejection)

**Proposed Method** : Use linear regression

## RQ2: Can video characteristics explain this relationship?
Does this relationship remain the same across video category types?
- Does a higher watch ratio carry the same implications for short and long videos?
- Are certain video categories more likely to exhibit high watch ratios alongside negative feedback?


## RQ3  — User Characteristics
How does the relationship between watch ratio and explicit user feedback vary across different user groups?
- Does this relationship differ between newly registered and long-standing users?
- Does this relationship differ between highly active and less active users?
- Do different user groups exhibit distinct engagement patterns when interacting with certain types of videos?

## RQ4 — Exposure Mechanisms
How does the relationship between watch ratio and explicit user feedback differ between randomly exposed and algorithmically recommended videos? [rand vs standard dataset]
Are high watch ratios associated with different probabilities of negative feedback under the two exposure mechanisms?
Do these differences vary across user groups and video categories?

## TODO:
1. Data wrangling and cleaning
