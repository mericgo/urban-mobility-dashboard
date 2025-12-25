🚇 Urban Mobility Data Warehouse & ETL Pipeline

This project implements a Data Warehouse (DW) and ETL (Extract – Transform – Load) pipeline for analyzing Istanbul rail system passenger mobility based on station, time, and age group dimensions.

The dataset is processed using Python (Pandas) and loaded into a MySQL-based star schema designed for analytical queries.

📊 Dataset

Dataset name:
ya-grubuna-gore-rayl-sistemler-istasyon-bazl-yolcu-ve-yolculuk-saylar-2024.csv

Source:
Istanbul rail transportation data (2024)

Content includes:

Station name & number

Rail line

Town

Passenger age groups

Transaction date (year / month / day)

Passenger count

Trip count

Geographic coordinates (latitude / longitude)

This dataset enables urban mobility analysis across Istanbul’s rail network.

🏗️ Data Warehouse Design

The project follows a Star Schema design.

Dimension Tables

dim_station

Station number

Station name

Line

Town

Latitude / Longitude

dim_age_group

Age group (e.g. 0-18, 30-60, 60+)

dim_time

Year

Month

Day

Fact Table

fact_mobility

station_id

age_group_id

time_id

passenger_count

trip_count

This structure supports fast analytical queries and scalable reporting.

🔄 ETL Pipeline

The ETL process is fully automated and modular.

1️⃣ Extract

Reads the raw CSV file

Loads data into a Pandas DataFrame

2️⃣ Transform

Builds a proper transaction date from year/month/day

Normalizes age groups (kept as categorical values)

Cleans numeric fields

Handles missing and invalid values

Prepares data for dimension & fact tables

3️⃣ Load

Loads dimension tables first:

Stations

Age groups

Time

Resolves foreign keys

Loads final data into fact_mobility

📁 Project Structure
etl_mobility/
│
├── main.py
├── data/
│   ├── __init__.py
│   ├── etl.py
│   ├── extract.py
│   ├── transform.py
│   ├── load_dim_station.py
│   ├── load_dim_age_group.py
│   ├── load_dim_time.py
│   ├── load_fact.py
│
└── .venv/

⚙️ Technologies Used

Python

Pandas

MySQL

Star Schema Modeling

ETL Architecture

Data Warehousing Concepts

📈 Example Analysis Output

The warehouse enables queries such as:

Most crowded stations in Istanbul

Passenger distribution by age group

Daily / monthly / yearly mobility trends

Station-based traffic comparisons

Example result:

Station Name        | Passenger Count
------------------- | ----------------
Mecidiyeköy Batı    | 14,420,008
Yenikapı-1          | 7,641,726
Kozyatağı           | 7,829,908

🎯 Why This Project Matters

This project demonstrates:

End-to-end ETL pipeline design

Real-world urban mobility data modeling

Strong understanding of Data Warehousing

Clean separation of extract, transform, and load stages

Production-ready analytical database design

🚀 Future Improvements

Add BI dashboards (Power BI / Tableau)

Automate ETL scheduling

Add indexing & performance optimizations

Extend dataset with multi-year data

👤 Author

Meriç Yıldırım
Data Engineering & Analytics focused project