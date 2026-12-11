# B100 Intelligence – Fundamental Analysis of NIFTY 100 Companies

<p align="center">
  <strong>A Financial Data Analysis and Business Intelligence Platform</strong>
</p>

## 📌 Project Overview

**B100 Intelligence – Fundamental Analysis** is a financial analysis and business intelligence project designed to analyse the financial performance and fundamental strength of companies in the NIFTY 100 universe.

The project combines financial datasets, SQL-based data warehousing, Python/Django backend development, React frontend visualisation and Power BI integration to support structured financial analysis.

It focuses on evaluating company performance through financial statements, profitability trends, financial health indicators and comparative analysis.

## 🎯 Project Objectives

- Analyse the financial performance of NIFTY 100 companies.
- Examine company profitability, growth and financial stability.
- Organise financial information using a structured SQL data warehouse.
- Calculate and present company financial health scores.
- Visualise financial trends through interactive dashboards.
- Support data-driven financial research and comparison.

## ✨ Key Features

### 1. Fundamental Financial Analysis
- Sales and revenue analysis.
- Operating profit analysis.
- Net profit evaluation.
- Earnings Per Share (EPS) analysis.
- Profitability and financial performance trends.

### 2. Company Financial Health Assessment

The project includes financial health scoring dimensions such as:

- Profitability Score
- Growth Score
- Leverage Score
- Cash Flow Score
- Dividend Score
- Trend Score
- Overall Financial Health Score

### 3. Financial Data Management
- Company information and sector classification.
- Balance sheet datasets.
- Profit and loss datasets.
- Cash flow datasets.
- Financial analysis workbooks.

### 4. Interactive Dashboard

The React frontend uses Chart.js to visualise financial information retrieved from the Django API.

### 5. SQL Data Warehouse and Power BI Integration

- Structured financial data warehouse.
- Company and sector dimensions.
- Financial reporting views.
- SQL queries for business intelligence.
- Power BI-compatible reporting views.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development and data processing |
| Django | Backend framework |
| Django REST Framework | API development |
| React.js | Frontend development |
| JavaScript | Frontend functionality |
| Chart.js | Financial data visualisation |
| SQL | Database management |
| Power BI | Business intelligence and reporting |
| Excel | Financial dataset management |

## 📂 Repository Structure

```text
B100-Inteligence-fundamental-analysis/
│
├── App.js
├── api.js
│
├── admin.py
├── manage.py
├── models.py
├── serializers.py
├── urls.py
├── views.py
│
├── warehouse_schema.sql
├── powerbi_views.sql
│
├── analysis.xlsx
├── balancesheet.xlsx
├── cashflow.xlsx
├── companies.xlsx
├── documents.xlsx
├── profitandloss.xlsx
├── prosandcons.xlsx
│
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

Install the following software:

- Python 3.x
- Node.js and npm
- SQL database compatible with the project's SQL scripts
- Power BI Desktop (for dashboard development)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Hamsa2003/B100-Inteligence-fundamental-analysis.git
```

```bash
cd B100-Inteligence-fundamental-analysis
```

### 2. Set Up the Python Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

Install the required packages after configuring the project's Python dependencies.

### 3. Configure the Database

- Configure the database connection in Django settings.
- Create the required database.
- Execute `warehouse_schema.sql`.
- Execute `powerbi_views.sql` after the required warehouse tables are available.
- Configure the company and financial datasets.

### 4. Run the Django Backend

```bash
python manage.py migrate
```

```bash
python manage.py runserver
```

The development server will run at:

```text
http://127.0.0.1:8000/
```

### 5. Configure the React Frontend

Install the frontend dependencies in the React application directory.

```bash
npm install
```

Start the frontend development server:

```bash
npm start
```

**Note:** The current repository does not include a complete frontend package configuration or Python dependency file. The frontend directory structure, dependency versions and database settings must be configured according to the actual development environment before running the complete application.

## 📊 Data Sources

The repository contains financial datasets in Excel format, including:

- Company information
- Balance sheet information
- Cash flow information
- Profit and loss statements
- Financial analysis data
- Company pros and cons

These datasets provide the foundation for financial analysis and reporting.

## 🔍 Expected Outcomes

- Better understanding of company financial performance.
- Identification of profitability and growth trends.
- Structured financial health assessment.
- Improved financial data visualisation.
- Interactive business intelligence reporting.
- Comparative analysis of companies across sectors.

## 🚀 Future Enhancements

- Automated financial data collection.
- Advanced financial ratio calculations.
- Machine learning-based financial health prediction.
- Company ranking and comparison.
- Enhanced interactive Power BI dashboards.
- Real-time financial data integration.

## 👩‍💻 Author

**Hamsaveni P**

GitHub: [Hamsa2003](https://github.com/Hamsa2003)

Project Repository: [B100 Intelligence – Fundamental Analysis](https://github.com/Hamsa2003/B100-Inteligence-fundamental-analysis)

## ⚠️ Disclaimer

This project is developed for educational, analytical and research purposes. Financial health scores and analysis outputs should not be considered investment recommendations. Always verify financial information before making investment decisions.

---

⭐ If you find this project useful, consider giving the repository a star!
