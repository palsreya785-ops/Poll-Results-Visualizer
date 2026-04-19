import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

# -------------------------------
# CREATE FOLDERS (if not exist)
# -------------------------------
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)

# -------------------------------
# STEP 1: CREATE SYNTHETIC DATA
# -------------------------------
np.random.seed(42)
n = 200

data = {
    "Timestamp": pd.date_range(start="2024-01-01", periods=n, freq="h"),
    "Age Group": np.random.choice(["18-24", "25-34", "35-44"], n),
    "Gender": np.random.choice(["Male", "Female"], n),
    "Preferred Tool": np.random.choice(["Python", "Excel", "R", "Power BI"], n),
    "Satisfaction (1-5)": np.random.randint(1, 6, n),
    "Region": np.random.choice(["East", "West", "North", "South"], n),
    "Feedback": np.random.choice([
        "Great tool", "Very useful", "Needs improvement",
        "Excellent", "Good", "Average experience"
    ], n)
}

df = pd.DataFrame(data)
df.to_csv("data/poll_data.csv", index=False)

# -------------------------------
# STEP 2: CLEANING
# -------------------------------
df = df.drop_duplicates()
df = df.dropna()

df["Preferred Tool"] = df["Preferred Tool"].str.strip().str.title()
df["Satisfaction (1-5)"] = pd.to_numeric(df["Satisfaction (1-5)"], errors="coerce")
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

df["Date"] = df["Timestamp"].dt.date

# -------------------------------
# STEP 3: ANALYSIS
# -------------------------------
tool_counts = df["Preferred Tool"].value_counts()
tool_percent = df["Preferred Tool"].value_counts(normalize=True) * 100

summary = pd.DataFrame({
    "Count": tool_counts,
    "Percentage (%)": tool_percent.round(2)
})

summary.to_csv("outputs/tool_summary.csv")

# -------------------------------
# STEP 4: VISUALIZATION
# -------------------------------

# Bar Chart
plt.figure()
sns.countplot(x="Preferred Tool", data=df)
plt.title("Tool Preference")
plt.savefig("images/bar_chart.png")
plt.close()

# Pie Chart
plt.figure()
tool_counts.plot.pie(autopct='%1.1f%%')
plt.title("Tool Share")
plt.ylabel("")
plt.savefig("images/pie_chart.png")
plt.close()

# Region-wise Chart
plt.figure()
sns.countplot(x="Region", hue="Preferred Tool", data=df)
plt.title("Region-wise Preference")
plt.savefig("images/region_chart.png")
plt.close()

# Histogram
plt.figure()
sns.histplot(df["Satisfaction (1-5)"], bins=5)
plt.title("Satisfaction Distribution")
plt.savefig("images/histogram.png")
plt.close()

# Line Plot (Trend)
daily = df.groupby("Date").size()

plt.figure()
daily.plot(marker='o')
plt.title("Daily Responses Trend")
plt.savefig("images/line_chart.png")
plt.close()

# Word Cloud
text = " ".join(df["Feedback"].astype(str))
wc = WordCloud(width=800, height=400, background_color='white').generate(text)

plt.figure()
plt.imshow(wc, interpolation='bilinear')
plt.axis("off")
plt.savefig("images/wordcloud.png")
plt.close()

print("✅ All files generated successfully!")