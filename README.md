
# 🏘️ Cologne Real Estate Analyzer (End-to-End Pipeline)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=flat&logo=python)
![Selenium](https://img.shields.io/badge/Web%20Scraping-Selenium-green?style=flat&logo=selenium)
![SQL](https://img.shields.io/badge/Database-MySQL-orange?style=flat&logo=mysql)
![Power BI](https://img.shields.io/badge/Visualization-Power%20BI-yellow?style=flat&logo=powerbi)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📋 Executive Summary

This repository hosts a fully automated data engineering and analysis pipeline designed to uncover rental market trends in **Cologne (Köln), Germany**. 
Unlike static datasets, this project builds its own dataset by scraping real-time listings from **ImmoScout24**, processing them via a SQL ETL pipeline, and visualizing actionable insights through an interactive dashboard.

The goal is to move beyond simple averages and understand the **micro-market dynamics** of Cologne: *Where is the premium supply? Which districts offer value? How does unit size impact pricing?*

---

## 🚀 Project Workflow

The project follows a linear **ELT (Extract, Load, Transform)** architecture:

### 1. Data Collection (Web Scraping)
**Tool:** Python (Selenium, Pandas)
* **Challenge:** ImmoScout24 uses dynamic pagination and anti-bot mechanisms.
* **Solution:** Built a robust scraper with randomized delays, user-agent spoofing, and dynamic URL construction to extract **1,800+ listings**.
* **Output:** Raw CSV containing Price, Area, Room Count, and Address.

### 2. Data Engineering (ETL)
**Tool:** MySQL
* **Cleaning:** Removed statistical outliers (e.g., parking spaces listed as apartments, prices < 200€) to ensure data integrity.
* **Feature Engineering:** Parsed raw unstructured address strings (e.g., *"Venloer Str, Ehrenfeld, Köln"*) to extract standardized **District Names** for geospatial clustering.

### 3. Visual Analytics
**Tool:** Power BI
* **Geospatial Analysis:** Interactive map clustering to visualize price heatmaps based on price/m².
* **Multivariate Analysis:** Scatter plots correlating Area vs. Price, colored by Room count.
* **Drill-Down:** Dynamic filtering by District and Apartment size.

---

## 📊 Key Insights & Discovery

* **Top Price Per m²:** **Neustadt/Nord** leads the market with an average of **~19.1€/m²**, surpassing traditional luxury areas like Marienburg (~18.2€/m²). This indicates a high demand for central, modern living spaces despite smaller unit sizes.
* **The "Müngersdorf" Anomaly:** Contrary to general assumptions, data reveals that **Müngersdorf** currently commands higher average rents (**~1,520€**) compared to its neighbor **Junkersdorf (~1,240€)** within this dataset, likely driven by a cluster of premium listings.
* **The "Micro-Living" Trend:** While **Neustadt/Nord** appears in the lower-price cluster on scatter plots due to its abundance of small studios (<40m²), it is actually the most expensive district by unit area. Tenants pay a premium for location, not space.
* **Supply Crunch:** The market is dominated by **2-room apartments (40%)**, while family-friendly units (4+ rooms) are scarce, making up only **8%** of total listings.

### Dashboard Preview
![Dashboard Screenshot](3_Dashboard/dashboard_screenshot.png)
*(An interactive view of the Cologne rental market)*



---

## 🛠️ Technical Architecture

| Component | Technology | Description |
| --- | --- | --- |
| **Scraper** | `Selenium` | Automates browser interaction to fetch dynamic content. |
| **Parser** | `Pandas` / `Regex` | Cleans raw text (e.g., "1.200 €") into numeric formats. |
| **Database** | `MySQL` | Stores data and handles complex transformations (SQL). |
| **Dashboard** | `Power BI` | Connects to DB for real-time visualization. |

---

## 💻 Installation & Usage

**1. Clone Repository**

```bash
git clone git clone https://github.com/parhamdvt/Cologne-Real-Estate-Analyzer

```

**2. Data Generation (Optional)**

* The raw data is already available in `0_Data/cologne_housing.csv`.
* To fetch fresh data, run the scraper:
```bash
pip install -r requirements.txt
python 1_Scraper/scraper.py

```



**3. Database Setup**

* Open your SQL client (Workbench / DBeaver).
* Run the script `2_SQL/data_cleaning.sql`.
* *Note: This will create the schema `cologne_housing`, import the CSV, and clean the data.*

**4. View Dashboard**

* Open `3_Dashboard/Real_Estate_Report.pbix` in Power BI Desktop.
* Ensure the data source points to your local MySQL instance.

---