# 🚇 Istanbul Rail Systems Passenger Analysis Dashboard

This project is an **interactive data warehouse & dashboard application** that analyzes **Istanbul rail system passenger data** using **real-world open datasets published by Istanbul Metropolitan Municipality (IBB)**.

The goal of the project is to demonstrate **Data Warehousing, ETL, SQL analytics, and dashboarding** skills with a real and meaningful dataset.

---

## 📊 Project Overview

- 📍 **City**: Istanbul  
- 🚇 **Domain**: Rail transportation & urban mobility  
- 🏛 **Data Source**: **Istanbul Metropolitan Municipality (IBB) – Open Data Portal**  
- 📅 **Year**: 2024  
- 📈 **Focus**: Passenger density, station usage, temporal trends, and demographic analysis  

The project follows a **Data Warehouse (Star Schema)** design and provides an **interactive Streamlit dashboard** for analysis.

---

## 🏛 Data Source (IBB Open Data)

All datasets used in this project are obtained from **IBB Open Data Portal**:

- Passenger counts by rail lines
- Station-based mobility data
- Temporal (monthly) passenger statistics
- Demographic group distributions (age groups)

🔗 Source: https://data.ibb.gov.tr  

> ⚠️ **Important**:  
> This project uses **real, publicly available government data**, not synthetic or mock data.

---

## 🧱 Data Warehouse Architecture

### ⭐ Star Schema

**Fact Table**
- `fact_mobility`
  - passenger_count
  - station_id
  - time_id
  - age_group_id

**Dimension Tables**
- `dim_station`
- `dim_time`
- `dim_age_group`

---

## 🛠 Technologies Used

- **Python**
- **MySQL**
- **SQLAlchemy**
- **Pandas**
- **Streamlit**
- **Docker & Docker Compose**

---

## 📊 Dashboard Features

✔️ Top 10 busiest stations  
✔️ Passenger distribution by age group  
✔️ Monthly passenger trends  
✔️ Interactive station-based passenger density map  
✔️ Sidebar filters:
- Month selection
- Station selection  

---

## 🗺️ Dashboard Preview

The dashboard includes an **interactive map** showing passenger density across Istanbul rail stations using latitude & longitude data.

---

## ▶️ How to Run (Local)

### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/istanbul-rail-dashboard.git
cd istanbul-rail-dashboard
