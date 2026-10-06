import pandas as pd

# Load the Sleep Efficiency dataset
df = pd.read_csv("Sleep_Efficiency.csv")

# ---------------------------------------------------------
# 1. SLEEP DURATION SCORE
# 7 to 9 hours is considered the ideal range.
# If sleep is outside this range, the score decreases
# by 20 points for every hour away from the ideal range.
# ---------------------------------------------------------
def duration_score(hours):
    if 7 <= hours <= 9:
        return 100
    elif hours < 7:
        return max(0, 100 - (7 - hours) * 20)
    else:
        return max(0, 100 - (hours - 9) * 20)


# ---------------------------------------------------------
# 2. SLEEP EFFICIENCY SCORE
# Sleep efficiency is stored as a decimal.
# Example: 0.85 means 85% efficiency.
# Multiplying by 100 converts it into a score out of 100.
# ---------------------------------------------------------
def efficiency_score(efficiency):
    if pd.isna(efficiency):
        return 70
    return efficiency * 100


# ---------------------------------------------------------
# 3. AWAKENING SCORE
# More awakenings mean lower sleep quality.
# 15 points are deducted for every awakening.
# Missing values are given a neutral score of 70.
# ---------------------------------------------------------
def awakening_score(awakenings):
    if pd.isna(awakenings):
        return 70
    return max(0, 100 - awakenings * 15)


# Apply the scoring functions to every row
df["Duration Score"] = df["Sleep duration"].apply(duration_score)
df["Efficiency Score"] = df["Sleep efficiency"].apply(efficiency_score)
df["Awakening Score"] = df["Awakenings"].apply(awakening_score)


# ---------------------------------------------------------
# 4. FINAL SLEEP SCORE
# Duration and efficiency have the highest importance.
# The three scores are combined using weighted average:
#
# 40% Duration + 40% Efficiency + 20% Awakenings
# ---------------------------------------------------------
df["Sleep Score"] = (
    0.40 * df["Duration Score"] +
    0.40 * df["Efficiency Score"] +
    0.20 * df["Awakening Score"]
)


# ---------------------------------------------------------
# 5. SLEEP QUALITY
# Convert the numerical Sleep Score into an easy-to-read
# category.
# ---------------------------------------------------------
def sleep_quality(score):
    if score >= 85:
        return "Excellent"
    elif score >= 70:
        return "Good"
    elif score >= 50:
        return "Fair"
    else:
        return "Poor"


df["Sleep Quality"] = df["Sleep Score"].apply(sleep_quality)


# Display the results
print("\nSleep Score Results")
print(df[
    ["ID", "Sleep duration", "Sleep efficiency",
     "Awakenings", "Sleep Score", "Sleep Quality"]
].head(10))


# Save the processed dataset
df.to_csv("sleep_score_output.csv", index=False)

print("\nSleep Score calculated successfully!")
print("Results saved to sleep_score_output.csv")
