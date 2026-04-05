# Steps to activate virtual envronment inside this project
Goto /Users/archanasubramaniyam/Documents/Workspace/AneganArts/GUVI_DS_PRACTICES/Project4/AppUserBehaviourSegmentation
python3 -m venv env
source env/bin/activate

To execute requrement.txt follow the command : pip install -r requirements.txt

------

# 📊 App User Behavior Segmentation Using Unsupervised Machine Learning

## 🚀 Project Overview

Modern applications generate massive amounts of user activity data, but extracting meaningful insights without labeled data is challenging.

This project applies **unsupervised machine learning (K-Means clustering)** to segment users based on their behavior and engagement patterns. The goal is to identify distinct user groups such as high-value users and at-risk users, enabling **data-driven business decisions**.

---

## 🎯 Objectives

* Segment users based on behavioral patterns
* Identify high-engagement and low-engagement users
* Detect churn-risk users
* Enable targeted marketing and retention strategies
* Support personalized user experience

---

## 🧠 Key Concepts & Techniques

* Data Cleaning & Preprocessing
* Exploratory Data Analysis (EDA)
* Feature Engineering & Selection
* Data Scaling using StandardScaler
* K-Means Clustering
* Optimal Cluster Selection (Elbow Method)
* Dimensionality Reduction (PCA)
* Cluster Profiling & Interpretation
* Business Insight Generation

---

## 📂 Dataset

* **Total Records:** 50,000 users
* **Features Include:**

  * User activity (sessions, duration, clicks)
  * Engagement metrics
  * Interaction metrics (notifications, searches)
  * Retention indicators (churn score, last login)
  * Experience metrics (crashes, support tickets)

---

## ⚙️ Tech Stack

* **Python**
* **Pandas, NumPy**
* **Matplotlib, Seaborn**
* **Scikit-learn**
* **Streamlit (Dashboard)**

---

## 🔄 Project Workflow

### 1. Data Understanding

* Explored dataset structure, distributions, and quality

### 2. Data Cleaning

* Handled missing values using median/mode
* Removed duplicates and inconsistencies
* Treated outliers

### 3. Feature Selection

* Selected behavior-driven features:

  * Engagement metrics
  * Activity patterns
  * Retention indicators

### 4. Data Scaling

* Applied **StandardScaler** to normalize features

### 5. Clustering Model

* Used **K-Means** for segmentation
* Determined optimal clusters using **Elbow Method**

### 6. Cluster Assignment

* Assigned each user to a cluster

### 7. PCA Visualization

* Reduced dimensions for visualization
* Validated cluster separation

### 8. Cluster Profiling

* Analyzed behavior of each segment

### 9. Business Insights

* Translated clusters into actionable strategies

---

## 📊 Results

### 🔹 Identified User Segments

| Cluster | Segment Name                   | Description                          |
| ------- | ------------------------------ | ------------------------------------ |
| 0       | High Engagement Users          | Highly active, loyal, low churn risk |
| 1       | Moderate Engagement Users      | Average usage, consistent activity   |
| 2       | Low Engagement / At-Risk Users | Low activity, high churn probability |
| 3       | Occasional Users               | Irregular usage patterns             |

---

## 💡 Business Impact

* 🎯 Targeted marketing campaigns
* 🔁 Improved user retention strategies
* ⭐ Personalized user experiences
* 📈 Better product decision-making
* 💰 Increased monetization opportunities

---

## 📈 PCA Visualization

Visual validation confirms clear separation between user segments.

---

## 🖥️ Streamlit Dashboard

An interactive dashboard was built using Streamlit to:

* View user segments
* Filter by cluster
* Analyze behavior metrics
* Visualize PCA clusters
* Generate business insights

---

## 📌 Key Learnings

* Importance of feature scaling in clustering
* How to evaluate unsupervised models
* Translating ML results into business insights
* Building end-to-end ML pipelines
* Creating interactive dashboards

---

## 🚀 Future Enhancements

* Deploy dashboard to cloud (Streamlit Cloud / AWS)
* Add real-time data pipeline
* Use advanced clustering (DBSCAN, GMM)
* Integrate with BI tools (Apache Superset)

---

