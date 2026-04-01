# Statistical Analysis Preview

## 1. What is one statistical question I plan to answer in Part 2?
Is the average daily Bitcoin return different from 0%?
In other words - does Bitcoin actually make money on average, 
or does it just go up and down randomly?

## 2. What is my outcome variable?
btc_daily_return — this is the percentage change in Bitcoin 
price from one day to the next.

## 3. What is my grouping variable?
greed_day — this tells us whether people were feeling Greedy 
(True) or Fearful (False) on that day.
We can compare Bitcoin returns on Greed days vs Fear days!

## 4. What is one binary variable I created, and why?
positive_return — this is True if Bitcoin went up that day, 
and False if it went down.
I created this so I can calculate the proportion of days 
where Bitcoin had a positive return.

## 5. What null and alternative hypotheses might I test?

### Test 1 — One sample t-test
- Null hypothesis: The average daily BTC return is 0%
- Alternative hypothesis: The average daily BTC return is not 0%

### Test 2 — Two sample t-test
- Null hypothesis: BTC returns are the same on Greed days and Fear days
- Alternative hypothesis: BTC returns are higher on Greed days than Fear days

### Test 3 — Proportion z-test
- Null hypothesis: The proportion of positive return days is 
  the same on Greed days and Fear days
- Alternative hypothesis: Positive return days are more common 
  on Greed days than Fear days

## 6. Which test do I think fits best, and why?
The two sample t-test fits best because:
- I have one continuous variable (btc_daily_return)
- I have one grouping variable (greed_day) with two groups
- I want to compare the average returns between the two groups
- This directly answers whether market sentiment affects 
  Bitcoin returns