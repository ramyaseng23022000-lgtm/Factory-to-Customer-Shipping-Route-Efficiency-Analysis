# Factory to Customer Shipping Route Efficiency Analysis

As a nationwide distributor, Nassau Candy Distributor ships goods from manufacturers to clients in several US states.
Customer satisfaction is significantly impacted by shipping efficiency in such operations; delays raise operating costs; and inefficient routes limit scalability. Logistics decisions are frequently made without route-level efficiency insight, even with abundant order and shipment data.

## 🍬 Nassau Candy Distributor — Shipping Route Efficiency Dashboard

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-purple?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly)
![Status](https://img.shields.io/badge/Status-Completed-success)

- In order to better understand delivery performance, pinpoint routes that are prone to delays, and enhance logistics decision-making, this study examines **Nassau Candy Distributor's shipping route efficiency**.
- In order to provide interactive insights like **lead time, delayed shipments, route efficiency, geographic bottlenecks, ship mode performance, and executive recommendations**, the dashboard transforms raw order and shipment data.

---

##  Live Dashboard

### 🔗 **Streamlit App:** https://factory-to-customer-shipping-route-efficiency-analysis-hkddpt3.streamlit.app/
---

## Project Objective

The main goal of this project is to give solution for important business question:

> **Which factory-to-customer shipping routes are efficient, and which routes are causing delays or logistics bottlenecks?**

By analyzing shipment records, this project helps logistics teams make data-driven decisions to reduce delays, improve route planning, and optimize shipping performance.

---

##  Key Performance Indicators

| KPI | Description |
|---|---|
| ⏱️ **Average Lead Time** | Average number of days between order date and ship date |
| 📦 **Total Shipments** | Total number of shipment records analyzed |
| ⚠️ **Delayed Shipments** | Shipments crossing the selected delay threshold |
| 💰 **Total Sales** | Total sales generated from filtered shipments |
| 📈 **Gross Profit** | Total gross profit from shipments |
| 🏆 **Efficiency Score** | Normalized score used to compare route performance |

---

##  Dashboard Features

###  Route Efficiency
- Top 10 fastest shipping routes
- Bottom 10 slowest shipping routes
- Lead time distribution by factory
- Monthly lead time trend in detailed mode

###  Geographic Map
- US state-level shipping heatmap
- Factory location markers
- Map views by average lead time, shipment volume, and delay percentage

###  Ship Mode Analysis
- Lead time comparison by ship mode
- Delay rate by shipping method
- Shipment volume by ship mode
- Division × Ship Mode performance heatmap

###  Route Drill-Down
- State-level shipment performance
- Product-wise lead time analysis
- Ship mode mix by selected state
- Order-level shipment timeline

### Bottleneck Detection
- Identifies high-volume states with long lead times
- Helps prioritize logistics improvement areas

### Executive Summary
- Automated business summary
- Best and worst routes
- Best and worst states
- Ship mode recommendations
- Actionable logistics improvement suggestions

---

##  Methodology

### 1. Data Cleaning
- Converted order and ship dates into datetime format
- Removed invalid date records
- Removed negative lead times
- Prepared clean shipment records for analysis

### 2. Feature Engineering
- Created **Lead Time** using:

```text
Lead Time = Ship Date - Order Date
```

- Mapped each product to its respective factory
- Created route labels using factory and destination information
- Extracted monthly order trends

### 3.  Analysis
- Grouped data by route, factory, state, division, and ship mode
- Calculated average lead time, shipment count, delay count, and delay percentage
- Created route efficiency scores and bottleneck indicators

### 4.  Dashboard Development
- Built an interactive Streamlit dashboard
- Added filters for date, ship mode, region, division, state, and delay threshold
- Used Plotly visualizations for charts, maps, and drill-down analysis

---

##  Key Insights

- 🚚 Delivery performance varies significantly across factory-to-state routes.
- 🗺️ Some states show higher average lead times and act as bottleneck zones.
- ⚠️ Routes with both high shipment volume and high lead time require immediate attention.
- 🚛 Ship mode strongly impacts delivery speed and delay percentage.
- 🏭 Factory-level performance comparison helps identify operational inefficiencies.

---

##  Tech Stack

| Tool | Purpose |
|---|---|
| **Python** | Data processing and analysis |
| **Pandas** | Data cleaning and transformation |
| **NumPy** | Numerical operations |
| **Plotly** | Interactive charts and maps |
| **Streamlit** | Web dashboard development |
| **Google Collab** | Exploratory data analysis |

---

##  Project Structure

```text
Factory-to-Customer-Shipping-Route-Efficiency-Analysis/
│
├── app.py                          # Streamlit dashboard application
├── EDA_nassauu_candy.ipynb         # Data analysis notebook
├── candy.xlsx                      # Dataset
├── requirements.txt                # Required Python packages
├── nassau candy.xlsx               # factory mapped dataset
└── README.md                       # Project documentation
```

---

##  How to Run Locally

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
cd <your-project-folder>
```

### 2. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit App

```bash
streamlit run app.py
```

---

##  Required Packages

```text
streamlit
pandas
numpy
plotly
```

---


##  Conclusion

This project serves as an example of how data analytics may enhance supply chain and logistics performance. The dashboard assists in determining where delivery operations are strong and where changes are required by examining shipping lead time, delay frequency, route efficiency, and geographic bottlenecks.

The dashboard offers an easy-to-use, interactive, and business-friendly way to track shipment performance and make more intelligent logistics choices.

---

##  Author

**Ramyadevi S**  
Data Analytics Project

---
