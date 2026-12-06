# Marketing A/B Testing and Advertising Performance Analysis

## 1. Project Overview

This project evaluates the effectiveness of online advertising through A/B testing, statistical hypothesis testing, and exploratory data analysis.

Using a dataset of 588,101 users, the project investigates whether commercial advertisements improve user conversion rates compared with public service announcements (PSAs). It also explores the relationship between advertising frequency, exposure timing, and conversion behaviour.

Python and SQL are used to process data, calculate business metrics, evaluate experimental outcomes, and generate actionable business insights.

## 2. Business Objectives

The project aims to answer the following business questions:

- Do commercial advertisements improve user conversion rates?
- What is the absolute and relative improvement in conversion rates?
- Is the observed difference statistically significant?
- How is advertising frequency associated with conversion rates?
- Which advertising exposure time groups demonstrate higher conversion rates?
- What is the potential incremental business value of the advertising campaign?

## 3. Dataset

Data source: [Marketing A/B Testing - Kaggle](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing)

The dataset contains 588,101 user-level observations.

| Variable | Description |
|---|---|
| user id | Unique user identifier |
| test group | Experimental group (ad) or control group (psa) |
| converted | Whether the user completed a conversion |
| total ads | Total number of advertisement exposures |
| most ads day | Day of the week with the most advertisement exposures |
| most ads hour | Hour of the day with the most advertisement exposures |

## 4. Tools and Technologies

- Python
- Pandas
- SQL
- DuckDB
- Statsmodels
- Matplotlib
- Visual Studio Code

## 5. Data Cleaning and Quality Assessment

Before conducting the analysis, several data quality checks were performed:

- Examined the dataset structure and data types.
- Checked for missing values.
- Checked for duplicate user identifiers.
- Removed the redundant index column.
- Examined the distribution of users across experimental groups.

The dataset contains no missing values recognised by Pandas and no duplicate user identifiers.

After removing the redundant column, the cleaned dataset contains 588,101 observations and six variables.

## 6. A/B Testing Analysis

### 6.1 Experimental Design

The dataset contains two groups:

- Treatment group (AD): users exposed to commercial advertisements.
- Control group (PSA): users exposed to public service announcements.

The primary performance metric is the conversion rate (CVR).

Conversion Rate = Number of Converted Users / Total Number of Users

### 6.2 Key Performance Indicators

| Metric | Treatment (AD) | Control (PSA) |
|---|---:|---:|
| Total Users | 564,577 | 23,524 |
| Converted Users | 14,423 | 420 |
| Conversion Rate | 2.5547% | 1.7854% |

| Performance Metric | Result |
|---|---:|
| Absolute Lift | 0.7692 percentage points |
| Relative Lift | 43.09% |

![Conversion Rate by Test Group](figures/conversion_rate.png)

The treatment group achieved a higher conversion rate than the control group, with a relative improvement of approximately 43.09%.

However, statistical hypothesis testing is required to determine whether the observed difference can be explained by random variation.

### 6.3 Statistical Hypothesis Testing

A two-proportion Z-test was conducted to evaluate the statistical significance of the difference between the two conversion rates.

- Null hypothesis (H0): The population conversion rates of the treatment and control groups are equal.
- Alternative hypothesis (H1): The population conversion rates of the two groups are different.
- Significance level: 0.05.

| Statistical Metric | Result |
|---|---:|
| Z-statistic | 7.3701 |
| P-value | 1.7053e-13 |
| Significance Level | 0.05 |
| Statistical Decision | Reject H0 |

The p-value is substantially below the significance level of 0.05. Therefore, the null hypothesis is rejected.

The results indicate a statistically significant difference in conversion rates between the two groups.

Under valid random assignment and other experimental assumptions, the results support a positive effect of commercial advertising on user conversion.

### 6.4 Confidence Interval

The 95% confidence interval for the absolute difference in conversion rates was calculated using the Newcombe method.

95% Confidence Interval: [0.5873, 0.9360] percentage points.

As the confidence interval does not include zero, the results provide further evidence of a positive difference in conversion rates.

## 7. Exploratory Data Analysis

### 7.1 Advertising Frequency Analysis

![Conversion Rate by Ad Frequency](figures/ad_frequency.png)

Users were segmented into five groups based on their total advertisement exposures.

| Advertisement Exposures | Users | Conversions | Conversion Rate |
|---|---:|---:|---:|
| 0-10 | 260,775 | 858 | 0.33% |
| 11-20 | 127,484 | 1,070 | 0.84% |
| 21-50 | 130,776 | 3,774 | 2.89% |
| 51-100 | 46,002 | 5,242 | 11.40% |
| More than 100 | 23,064 | 3,899 | 16.91% |

The results demonstrate a positive association between advertisement exposure frequency and conversion rates.

Users with more than 100 advertisement exposures achieved the highest observed conversion rate of 16.91%, compared with 0.33% among users with 0-10 exposures.

No decline in conversion rates was observed across the selected exposure groups.

However, this relationship does not necessarily imply causation. Users with higher engagement or purchase intentions may also receive more advertisements. Further controlled experiments are required to determine the optimal advertising frequency.

### 7.2 Day-of-Week Analysis

![Conversion Rate by Day](figures/conversion_by_day.png)

| Day | Conversion Rate |
|---|---:|
| Monday | 3.28% |
| Tuesday | 2.98% |
| Wednesday | 2.49% |
| Thursday | 2.16% |
| Friday | 2.22% |
| Saturday | 2.11% |
| Sunday | 2.45% |

Users whose advertisement exposures occurred most frequently on Monday achieved the highest observed conversion rate, followed by Tuesday.

Saturday demonstrated the lowest observed conversion rate.

These findings suggest that advertising schedules could be investigated further through controlled experiments focusing on different days of the week.

### 7.3 Hour-of-Day Analysis

![Conversion Rate by Hour](figures/conversion_by_hour.png)

The analysis reveals variation in conversion rates across users grouped by their most frequent advertisement exposure hour.

Key findings include:

- The highest observed conversion rate occurred in the 16:00 exposure group, at approximately 3.08%.
- The 02:00 exposure group demonstrated the lowest conversion rate, at approximately 0.73%.
- Several afternoon and evening exposure groups demonstrated relatively high conversion rates.

These findings provide potential directions for further advertising scheduling experiments.

However, the dataset records the most frequent advertisement exposure hour rather than the actual conversion time. Therefore, these results should be interpreted as descriptive associations rather than causal evidence.

## 8. Business Impact Analysis

### 8.1 Incremental Conversions

Incremental conversions represent the estimated additional conversions generated by commercial advertising relative to the control condition.

Incremental Conversions = Absolute Lift × Treatment Group Size

The estimated incremental conversions are approximately 4,343 users, assuming valid experimental conditions.

This estimate distinguishes additional conversions associated with the advertising intervention from conversions that would otherwise be expected under the control condition.

### 8.2 ROI Scenario Analysis

As the dataset does not contain actual advertising costs or revenue information, a hypothetical financial scenario was constructed.

Assumptions:

- Contribution per incremental conversion: RMB 50.
- Incremental advertising expenditure: RMB 100,000.

| Business Metric | Estimated Result |
|---|---:|
| Incremental Conversions | 4,343 |
| Incremental Contribution | RMB 217,149 |
| Advertising Expenditure | RMB 100,000 |
| Incremental Profit | RMB 117,149 |
| ROI | 117.15% |
| Break-even Contribution per Conversion | RMB 23.03 |

Under these assumptions, the advertising campaign would generate a positive incremental return.

These figures represent a hypothetical scenario rather than actual financial performance.

## 9. SQL Analysis

SQL analysis was conducted using DuckDB to calculate key performance indicators directly from the original CSV dataset.

The SQL analysis includes:

- Total user counts.
- Duplicate user checks.
- Experimental group distribution.
- Conversion counts and conversion rates.
- Absolute and relative lift.
- Advertising frequency segmentation.
- Day-of-week and hour-of-day analysis.

SQL provides an alternative approach to the Pandas analysis and enables cross-checking of the calculated business metrics.

## 10. Business Recommendations

Based on the analysis, the following recommendations are proposed:

1. Consider further commercial advertising experiments, given the statistically significant improvement in conversion rates.

2. Conduct controlled frequency experiments to identify an appropriate advertisement exposure limit and evaluate potential advertising fatigue.

3. Investigate Monday and afternoon advertising schedules through additional randomised experiments before making budget allocation decisions.

4. Collect actual advertising costs and conversion value data to evaluate incremental profitability and return on investment.

5. Monitor both statistical significance and business value when assessing future advertising campaigns.

## 11. Limitations

- The dataset does not specify the exact conversion behaviour.
- The treatment and control groups have substantially different sample sizes, and the intended allocation ratio is not available.
- Complete randomisation and experimental implementation records are unavailable.
- Advertising frequency may be influenced by user engagement and other confounding factors.
- Advertisement exposure timing does not represent actual conversion timing.
- Frequency and timing analyses are exploratory and do not establish causal relationships.
- Actual advertising costs and conversion revenue are unavailable. ROI calculations are based on hypothetical assumptions.

## 12. Project Structure

    Marketing-AB-Testing/
    ├── data/
    │   └── marketing_AB.csv
    ├── figures/
    │   ├── conversion_rate.png
    │   ├── ad_frequency.png
    │   ├── conversion_by_day.png
    │   └── conversion_by_hour.png
    ├── results/
    │   ├── frequency_analysis.csv
    │   ├── frequency_ab_analysis.csv
    │   ├── day_analysis.csv
    │   ├── day_ab_analysis.csv
    │   ├── hour_analysis.csv
    │   └── hour_ab_analysis.csv
    ├── analysis.py
    ├── analysis.sql
    ├── run_sql.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## 13. How to Run

1. Download the dataset from the Kaggle link provided above.

2. Create a data folder and place the dataset at:

       data/marketing_AB.csv

3. Install the required Python packages:

       python -m pip install -r requirements.txt

4. Run the Python analysis from the project root directory:

       python analysis.py

5. Run the SQL analysis:

       python run_sql.py

The generated visualisations and statistical tables are stored in the figures and results directories.

## 14. Conclusion

This project demonstrates an end-to-end advertising performance analysis workflow, integrating Python, SQL, statistical hypothesis testing, exploratory data analysis, data visualisation, and business impact evaluation.

The treatment group achieved a relative conversion rate improvement of approximately 43.09%, with statistically significant results. Further controlled experiments and actual financial data would support more reliable advertising optimisation and business decisions.# Marketing A/B Testing and Advertising Performance Analysis

