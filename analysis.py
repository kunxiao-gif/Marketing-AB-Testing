import os

os.makedirs("figures", exist_ok=True)
os.makedirs("results", exist_ok=True)

import pandas as pd
df=pd.read_csv("data/marketing_AB.csv")

print(df.head())
print(df.shape)
print(df.columns)
df.info()
print(df["user id"].duplicated().sum())
df = df.drop(columns=["Unnamed: 0"])
print(df.shape)
print(df["test group"].value_counts())
print(df.groupby('test group')["converted"].sum())
print(df.groupby("test group")["converted"].mean())
cvr=(df.groupby("test group")["converted"].mean())
print(cvr["ad"] - cvr["psa"])
print((cvr["ad"] - cvr["psa"]) / cvr["psa"])

from statsmodels.stats.proportion import proportions_ztest
count = df.groupby("test group")["converted"].sum().reindex(["ad", "psa"]).tolist()
nobs = df["test group"].value_counts().reindex(["ad", "psa"]).tolist()
z_stat, p_value = proportions_ztest(count, nobs)
print(z_stat, p_value)

from statsmodels.stats.proportion import confint_proportions_2indep

lower, upper = confint_proportions_2indep(
    count[0], nobs[0],
    count[1], nobs[1],
    method="newcomb",
    alpha=0.05
)

print(lower, upper)

print(df["total ads"].describe())
df["ads group"] = pd.cut(
    df["total ads"],
    bins=[-1, 10, 20, 50, 100, float("inf")],
    labels=["0-10", "11-20", "21-50", "51-100", "100+"]
)
frequency = df.groupby("ads group", observed=True)["converted"].agg(
    ["count", "sum", "mean"]
)

print(frequency)
frequency.columns = ["users", "conversions", "cvr"]

print(frequency)
frequency_ab = df.groupby(
    ["ads group", "test group"], observed=True
)["converted"].agg(["count", "sum", "mean"])

print(frequency_ab)

day_analysis = df.groupby("most ads day")["converted"].agg(
    ["count", "sum", "mean"]
)

print(day_analysis)
print(day_analysis.sort_values("mean", ascending=False))

day_ab = df.groupby(
    ["most ads day", "test group"]
)["converted"].agg(["count", "sum", "mean"])

print(day_ab)
hour_analysis = df.groupby("most ads hour")["converted"].agg(
    ["count", "sum", "mean"]
)

print(hour_analysis)
hour_ab = df.groupby(
    ["most ads hour", "test group"]
)["converted"].agg(["count", "sum", "mean"])

print(hour_ab)

import matplotlib.pyplot as plt

(cvr * 100).plot(kind="bar")

plt.title("Conversion Rate by Test Group")
plt.xlabel("Test Group")
plt.ylabel("Conversion Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("figures/conversion_rate.png")
plt.close()

(frequency["cvr"] * 100).plot(
    kind="line", marker="o"
)

plt.title("Conversion Rate by Ad Frequency")
plt.xlabel("Ad Frequency")
plt.ylabel("Conversion Rate (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig("figures/ad_frequency.png")
plt.close()

days = ["Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"]

day_analysis = day_analysis.reindex(days)

(day_analysis["mean"] * 100).plot(kind="bar")

plt.title("Conversion Rate by Day")
plt.xlabel("Day of Week")
plt.ylabel("Conversion Rate (%)")
plt.tight_layout()
plt.savefig("figures/conversion_by_day.png")
plt.close()

(hour_analysis["mean"] * 100).plot(
    kind="line", marker="o"
)

plt.title("Conversion Rate by Hour")
plt.xlabel("Hour")
plt.ylabel("Conversion Rate (%)")
plt.xticks(range(24))
plt.grid(True)
plt.tight_layout()
plt.savefig("figures/conversion_by_hour.png")
plt.close()


incremental_conversions = (
    cvr["ad"] - cvr["psa"]
) * nobs[0]
print(incremental_conversions)
value_per_conversion = 50
ad_cost = 100000
incremental_value = incremental_conversions * value_per_conversion
profit = incremental_value - ad_cost
roi = profit / ad_cost

print("Incremental value:", incremental_value)
print("Profit:", profit)
print("ROI:", roi)
break_even = ad_cost / incremental_conversions
print("Break-even value:", break_even)

frequency.to_csv("results/frequency_analysis.csv")
frequency_ab.to_csv("results/frequency_ab_analysis.csv")
day_analysis.to_csv("results/day_analysis.csv")
day_ab.to_csv("results/day_ab_analysis.csv")
hour_analysis.to_csv("results/hour_analysis.csv")
hour_ab.to_csv("results/hour_ab_analysis.csv")