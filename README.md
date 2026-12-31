# Smart Electrical & Communication Infrastructure Monitoring and Predictive Maintenance System

## 1. Project Overview

This project is a Python-based monitoring and predictive maintenance system designed to analyse electrical infrastructure parameters and communication network performance.

The system uses simulated engineering data to monitor transformer operating conditions, identify abnormal parameter values, analyse communication performance, and classify maintenance priority using a Machine Learning model.

An interactive Streamlit dashboard provides visual insights into the monitoring data.

## 2. Project Objectives

- Generate and analyse simulated transformer monitoring data.
- Monitor electrical parameters such as voltage, current, temperature and load.
- Analyse communication parameters such as network latency, packet loss and uptime.
- Identify abnormal operating conditions using rule-based thresholds.
- Store and analyse engineering data using SQLite and SQL.
- Generate automated Excel engineering reports.
- Build a Machine Learning model for maintenance priority classification.
- Develop an interactive monitoring dashboard.

## 3. Technologies Used

| Technology | Application |
|---|---|
| Python | Core programming |
| Pandas | Data analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| SQLite | Database management |
| SQL | Engineering data analysis |
| OpenPyXL | Excel report generation |
| Streamlit | Interactive dashboard |
| Joblib | Model serialization |

## 4. Electrical and Communication Parameters

**Electrical parameters**
- Voltage (V)
- Current (A)
- Temperature (°C)
- Load (%)

**Communication parameters**
- Network latency (ms)
- Packet loss (%)
- Network uptime (%)

The dataset contains 150 simulated records covering five transformers over 30 days.

## 5. Project Modules

1. Simulated engineering dataset generation.
2. Data cleaning and quality analysis.
3. Electrical condition monitoring.
4. Communication network analysis.
5. Engineering data visualization.
6. SQLite database integration.
7. SQL-based performance analysis.
8. Automated Excel reporting.
9. Machine Learning maintenance classification.
10. Maintenance priority prediction.
11. Interactive Streamlit dashboard.
12. CSV data export.

## 6. Machine Learning

A Random Forest Classifier was developed to classify maintenance priority into:

- HIGH
- MEDIUM
- NORMAL

**Model configuration:**
- Algorithm: Random Forest Classifier
- Number of estimators: 100
- Training/testing split: 70:30
- Random state: 42

**Observed test accuracy:** 95.56%

Note: The classification labels were generated using rule-based thresholds from the same input parameters. Therefore, this result measures how well the model reproduces those rules, not independently validated real-world fault prediction. The HIGH-priority class has limited test samples.

## 7. Dashboard Features

- Transformer selection.
- Date-range filtering.
- Electrical parameter monitoring.
- Communication performance visualization.
- Maintenance priority analysis.
- Machine Learning predictions.
- Raw monitoring data display.
- Filtered CSV data download.

## 8. How to Run the Project

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Run the interactive dashboard:

```powershell
streamlit run src/dashboard_app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 9. Project Structure

```text
Smart_ECE_Monitoring_Project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│
├── src/
│
├── sql/
│
├── dashboard/
│
├── reports/
│
├── documentation/
│   └── README.md
│
└── requirements.txt
```

## 10. Engineering Insights

- Transformer-wise electrical performance can be compared.
- Communication latency and packet loss can be analysed.
- Rule-based monitoring helps identify records requiring further investigation.
- Machine Learning can reproduce maintenance priority classifications.
- Interactive visualizations make engineering data easier to understand.

## 11. Limitations

- All monitoring records are simulated.
- No physical transformer or communication hardware is connected.
- Thresholds are illustrative and are not certified engineering limits.
- Machine Learning predictions are not validated against real-world maintenance events.
- The project is an educational engineering analytics prototype.

## 12. Future Improvements

- Integration with real IoT sensors.
- Real-time monitoring through MQTT.
- Time-series forecasting.
- Anomaly detection using advanced Machine Learning.
- Integration with industrial SCADA systems.
- Validation using real operational datasets.

## 13. Conclusion

This project demonstrates the integration of Electrical and Electronics Engineering concepts with Python programming, data analytics, SQL, Machine Learning and dashboard development.

It provides an educational prototype for understanding infrastructure monitoring, communication network analysis and predictive maintenance workflows.