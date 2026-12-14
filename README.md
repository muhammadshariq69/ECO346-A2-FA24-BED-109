# ECO346 Assignment 2 – FA24-BED-109 (Section B)

Focus country: Bulgaria (BGR). Group: Bulgaria, Congo Rep., Sri Lanka, Namibia, Indonesia + Pakistan.
Language: Python. Run `pip install -r requirements.txt` then `python code/run_all.py`.
Numbers below come from `results.json` (created by the code).

## Question 1
**World ranks of Bulgaria:** I1 = 52, I2 = 50, I3 = 55 (out of 137 countries)

Written answer (~120 words): Bulgaria sits in the upper-middle of the world ranking under all three indices, between 50th and 55th. Moving from the arithmetic mean (I1) to the geometric mean (I2) lifts it two places, because the geometric mean penalises countries with one weak indicator and Bulgaria's five scores are fairly even (0.70–0.97). Adding female labour-force participation (I3) drops it three places, since its score there (0.50) is its lowest. The wider group is more affected: the mean absolute rank change is 2.2 places from I1 to I2 but 6.0 from I1 to I3. Pakistan falls most (116 to 128 under I3), showing that rankings depend on which indicators and which aggregation rule are chosen.

## Question 2
**Least correlated indicator:** Female labour-force participation (`lfp_female`), mean |Spearman ρ| = 0.04

Written answer (~120 words): Female labour-force participation is almost unrelated to the other seven indicators. Its rank correlations with them lie between −0.07 and 0.13, and its mean absolute correlation is 0.04, against 0.56–0.70 for every other indicator. By contrast, GDP per capita, life expectancy, under-5 mortality, internet use, tertiary enrolment and fertility form a tightly linked cluster (|ρ| mostly above 0.75), and urbanisation is moderately linked to it. A plausible reason is that female participation is not monotonic in development: it can be high in poor agrarian economies and in rich ones, and low in middle-income or conservative-norm countries. This is why adding it in I3 changes the ranks more than switching to a geometric mean does.

## Question 3
**Base year:** 1950  **Average annual growth 1950–2022:** 2.86 %

Written answer (~150 words): I use 1950 as the base year because it is the first year of the balanced Maddison panel, so the index shows Bulgaria's whole post-war path and is comparable with Question 4. The four views show the same data differently. The linear level (a) makes recent growth look dramatic and early changes look small; the log axis (b) shows proportional growth, so a straight line means constant growth; the index (c) tells us how many times richer Bulgaria is than in 1950 but depends on the base year; the log series with trends (d) separates the long-run path from short-run swings. Average growth is the change in log GDP per capita divided by 72 years, giving 2.86 % a year. The centred 5-year moving average cannot be computed for 2021–2022 (missing values at the ends), whereas the HP filter (λ = 100) yields a trend through 2022. The 2020 dip is smoothed out by both, so the trend should not be read as the actual 2020 outcome.

## Question 4
**Doubling year (Bulgaria):** 1963  **SD of log GDPpc, six countries:** 1950 = 0.49, 2022 = 0.58

Written answer (~150 words): Bulgaria's GDP per capita doubled relative to 1950 in 1963, the earliest of the six countries. Indonesia followed in 1977, Congo Rep. in 1981, Pakistan in 1983, Sri Lanka in 1991 and Namibia in 2011, so the group took almost five decades to pass this milestone. The event-time figure aligns countries at their own doubling year, which shows whether growth speeds up or slows afterwards, instead of comparing calendar years. For sigma convergence, the standard deviation of log GDP per capita across the six countries rose from 0.49 in 1950 to 0.58 in 2022, and across all 141 countries from 0.94 to 1.27. Dispersion therefore increased, which means no sigma convergence, in this group or in the world. The group's spread rises less than the world's, but with only six countries this comparison is weak evidence. (Sample SD, ddof = 1; with ddof = 0 the group values are 0.45 and 0.53.)
