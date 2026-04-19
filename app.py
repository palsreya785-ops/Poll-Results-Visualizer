import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
df = pd.read_csv("data/poll_data.csv")

st.title("📊 Poll Results Visualizer")

# Sidebar filters
st.sidebar.header("Filters")
selected_tool = st.sidebar.multiselect(
    "Select Tool",
    df["Preferred Tool"].unique(),
    default=df["Preferred Tool"].unique()
)

filtered_df = df[df["Preferred Tool"].isin(selected_tool)]

# Show Data
if st.checkbox("Show Raw Data"):
    st.dataframe(filtered_df)

# Bar Chart
st.subheader("Tool Preference")
fig1, ax1 = plt.subplots()
sns.countplot(x="Preferred Tool", data=filtered_df, ax=ax1)
st.pyplot(fig1)

# Pie Chart
st.subheader("Tool Share")
tool_counts = filtered_df["Preferred Tool"].value_counts()

fig2, ax2 = plt.subplots()
tool_counts.plot.pie(autopct='%1.1f%%', ax=ax2)
ax2.set_ylabel("")
st.pyplot(fig2)

# Region Chart
st.subheader("Region-wise Preference")
fig3, ax3 = plt.subplots()
sns.countplot(x="Region", hue="Preferred Tool", data=filtered_df, ax=ax3)
st.pyplot(fig3)

# Histogram
st.subheader("Satisfaction Distribution")
fig4, ax4 = plt.subplots()
sns.histplot(filtered_df["Satisfaction (1-5)"], bins=5, ax=ax4)
st.pyplot(fig4)

# Line Chart
st.subheader("Daily Trend")
df["Date"] = pd.to_datetime(df["Timestamp"]).dt.date
daily = df.groupby("Date").size()
st.line_chart(daily)

# Word Cloud
st.subheader("Feedback Word Cloud")
text = " ".join(filtered_df["Feedback"].astype(str))
wc = WordCloud().generate(text)

fig5, ax5 = plt.subplots()
ax5.imshow(wc)
ax5.axis("off")
st.pyplot(fig5)