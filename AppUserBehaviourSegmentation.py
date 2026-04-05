import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("final_user_segments.csv")

# Title
st.title("📊 App User Behavior Segmentation Dashboard")

# Sidebar filter
cluster_filter = st.sidebar.selectbox(
    "Select Cluster",
    options=["All"] + list(df['cluster_name'].unique())
)

# Filter data
if cluster_filter != "All":
    df_filtered = df[df['cluster_name'] == cluster_filter]
else:
    df_filtered = df

# Show data
st.subheader("User Data")
st.dataframe(df_filtered.head())

# Cluster distribution
st.subheader("Cluster Distribution")
cluster_counts = df['cluster_name'].value_counts()

fig1, ax1 = plt.subplots()
cluster_counts.plot(kind='bar', ax=ax1)
st.pyplot(fig1)

# Key metrics
st.subheader("Cluster-wise Metrics")

metrics = [
    'sessions_per_week',
    'avg_session_duration_min',
    'engagement_score',
    'churn_risk_score'
]

cluster_profile = df.groupby('cluster_name')[metrics].mean()

fig2, ax2 = plt.subplots(figsize=(10, 5))
cluster_profile.plot(kind='bar', ax=ax2)
st.pyplot(fig2)

# PCA Visualization
st.subheader("PCA Cluster Visualization")

if 'PC1' in df.columns and 'PC2' in df.columns:
    fig3, ax3 = plt.subplots()
    sns.scatterplot(
        data=df,
        x='PC1',
        y='PC2',
        hue='cluster_name',
        ax=ax3
    )
    st.pyplot(fig3)
else:
    st.info("PCA visualization not available. Please run PCA step.")

# Business insights
st.subheader("Business Insights")

insights = {
    "High Engagement Users": "Focus on retention and premium offers",
    "Moderate Engagement Users": "Increase engagement with personalization",
    "Low Engagement / At-Risk Users": "Run retention campaigns",
    "Occasional Users": "Improve usage consistency"
}

for cluster, insight in insights.items():
    st.write(f"**{cluster}:** {insight}")