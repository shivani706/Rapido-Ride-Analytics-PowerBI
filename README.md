# 🚖 Rapido Ride Analytics Dashboard (Power BI)

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)
![Power Query](https://img.shields.io/badge/Power_Query-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

An interactive, business intelligence dashboard built in Power BI to analyze urban ride-sharing performance, revenue leakage, cancellation drivers, and customer satisfaction metrics using a Rapido ride dataset.

---

## 📊 Executive Overview & Preview

![Executive Overview](dashboard.png)
![Dashboard 2](image.png)

---

## 🎯 Business Problem & Objectives

Ride-sharing platforms face operational challenges such as revenue loss from ride cancellations, supply-demand imbalances across vehicle categories, and service quality variations across cities.

This project aims to solve these business challenges by answering key operational questions:
- What is the total revenue generated vs. lost revenue due to cancellations?
- Which vehicle categories (Bike, Auto, Cab) drive maximum revenue?
- What are the main drivers behind driver-initiated vs. customer-initiated cancellations?
- How do customer satisfaction ratings correlate with ride distance and completion rates?

---

## 🛠️ Data Architecture & Pipeline

### 1. Data Generation & Ingestion
- Synthetic dataset generated using a custom Python script (`rapido_rides.py`) simulating 1,000+ ride transactions across major Indian metropolitan cities (Bangalore, Hyderabad, Delhi, Mumbai, Chennai).

### 2. Data Cleaning & Transformation (Power Query)
- Configured data types for numeric, categorical, and date fields.
- Created conditional columns (`Is_Completed`, `Is_Cancelled`) to optimize aggregation logic.

### 3. Data Modeling (Star Schema)
- Created a dynamic **`Dim_Date`** dimension table for time-intelligence calculations.
- Established a $1:*$ single-direction relationship between `Dim_Date[Date]` and `rapido_rides[Date]`.

---

## 📐 Key DAX Measures

| Measure Name | DAX Formula | Description |
| :--- | :--- | :--- |
| **Total Revenue** | `SUM(rapido_rides[Fare_Amount])` | Total gross revenue generated from completed rides |
| **Total Bookings** | `COUNT(rapido_rides[Booking_ID])` | Total number of ride requests |
| **Completed Rides** | `CALCULATE([Total Bookings], rapido_rides[Booking_Status] = "Completed")` | Total successfully fulfilled rides |
| **Cancelled Rides** | `CALCULATE([Total Bookings], rapido_rides[Booking_Status] <> "Completed")` | Total cancelled rides |
| **Cancellation Rate %** | `DIVIDE([Cancelled Rides], [Total Bookings], 0)` | Proportion of unfulfilled booking requests |
| **Avg Customer Rating**| `AVERAGE(rapido_rides[Customer_Rating])` | Average rating given by customers for completed trips |

---

## 📈 Key Insights & Business Recommendations

1. **Revenue Contribution:** Bikes account for the highest volume of rides, while Cabs contribute higher average revenue per trip.
2. **Cancellation Leakage:** Driver delays and change-of-mind issues form the top drivers for cancellations, leading to actionable opportunities for dispatch SLA improvements.
3. **Geographic Performance:** High completed ride density observed in key tech hubs, providing operational insight for targeted driver incentive programs.

---

## 🚀 How to Run / View This Project

1. Download or clone this repository:
   ```bash
   git clone [https://github.com/shivani706/Rapido-Ride-Analytics-PowerBI.git]
