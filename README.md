# Uptime360 – Website Uptime & Performance Monitoring System

\<p align="center">   \<strong>Monitor • Analyse • Improve\</strong> \</p>

Uptime360 is a Python-based website uptime and performance monitoring system that automatically checks website availability, measures response time, detects failures, and stores monitoring records in an SQLite database.

The collected data is analysed using Pandas and presented through an interactive Streamlit dashboard with visualizations created using Plotly.

## 🚀 Features

- **Automated Monitoring:** Checks configured websites every 5 minutes.
- **HTTP Status Tracking:** Records HTTP status codes to identify successful and failed requests.
- **Response Time Measurement:** Measures how long each website takes to respond.
- **Failure Detection:** Records failed requests and error messages.
- **Data Storage:** Stores monitoring history in an SQLite database.
- **Data Analysis:** Calculates uptime percentage, successful checks, failed checks, and average response time.
- **Interactive Dashboard:** Displays monitoring statistics and visualizations.
- **Automatic Refresh:** Dashboard refreshes every 60 seconds.

## 🛠️ Technology Stack

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| Python 3.12  | Core programming language |
| Requests     | Sending HTTP requests     |
| SQLite       | Database storage          |
| Pandas       | Data analysis             |
| Streamlit    | Interactive dashboard     |
| Plotly       | Data visualization        |
| Git & GitHub | Version control           |

## 🏗️ System Architecture

```text
        Monitored Websites
                |
                v
      Python Monitoring Engine
                |
                v
   HTTP Status & Response Time
                |
                v
        SQLite Database
                |
                v
         Pandas Analysis
                |
                v
       Streamlit Dashboard
                |
                v
       Interactive Charts
```

## 📂 Project Structure

```text
Uptime360/
│
├── monitor.py
├── database.py
├── analysis.py
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── monitoring.db
│
└── venv/
```

**Note:** The local database and virtual environment should not be uploaded to GitHub.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/uptime360.git
```

### 2. Navigate to the project folder

```bash
cd uptime360
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the monitoring engine

Open a terminal and run:

```bash
python monitor.py
```

### 7. Launch the Streamlit dashboard

Open another terminal, activate the virtual environment, and run:

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser at:

```text
http://localhost:8501
```

## 📊 Uptime Calculation

Uptime percentage is calculated using:

**Uptime (%) = (Successful Checks / Total Checks) × 100**

For example, if 285 out of 288 checks are successful:

**Uptime = (285 / 288) × 100 = 98.96%**

## 📈 Dashboard

The dashboard provides:

- Total monitoring checks
- Successful checks
- Failed checks
- Website uptime percentage
- Average response time
- Website-wise performance comparison
- Uptime comparison charts
- Response-time trend analysis

## ⚠️ Current Limitations

- The system currently runs locally.
- Five websites are configured for monitoring.
- Monitoring stops when the script or computer stops.
- Email and SMS notifications are not implemented.

## 🔮 Future Enhancements

- Cloud deployment for continuous monitoring.
- Email and SMS notifications.
- Support for monitoring more websites.
- Historical performance reports.
- Advanced performance analytics.

## 🎓 Project Information

**Project Name:** Uptime360 – Website Uptime & Performance Monitoring System

**Student:** Mitesh M Dalal

**Department:** Information Technology

**University:** Alliance University

## 📌 Conclusion

Uptime360 provides an automated approach to monitoring website availability and performance. By combining Python, SQLite, Pandas, Streamlit, and Plotly, the system collects, stores, analyses, and visualizes website monitoring data in one place.

---

**Uptime360 – Monitor • Analyse • Improve**

## 🌐 Live Demo

**Uptime360 – Website Uptime & Performance Monitoring System**

🔗 **Live Dashboard:** https://uptime360-jyfj6xaghpjkfknbssljxj.streamlit.app/

Monitor website availability, track response times, detect failures, and analyse website performance in real time.
