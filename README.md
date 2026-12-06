<div align="center">

# FINANCE BI

### Automated Financial Data Pipeline & Analytics

An end-to-end Business Intelligence solution for automated Bitcoin market data processing and interactive analytics.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Yahoo Finance](https://img.shields.io/badge/Yahoo_Finance-6001D2?style=for-the-badge&logo=yahoo&logoColor=white)

![ETL](https://img.shields.io/badge/Pipeline-ETL-00897B?style=flat-square)
![Frequency](https://img.shields.io/badge/Frequency-Hourly-blue?style=flat-square)
![Asset](https://img.shields.io/badge/Asset-BTC--USD-F7931A?style=flat-square&logo=bitcoin&logoColor=white)
![DirectQuery](https://img.shields.io/badge/Power_BI-DirectQuery-yellow?style=flat-square)

---

[Overview](#project-overview) |
[Architecture](#system-architecture) |
[Dashboards](#dashboard-preview) |
[Installation](#installation-and-configuration) |
[Results](#performance-and-validation)

</div>

---

## Project Overview

Finance BI is an academic Business Intelligence and Data Engineering project designed to automate the complete lifecycle of financial market data, from acquisition to interactive visualization.

The solution extracts historical Bitcoin data from Yahoo Finance, computes technical indicators using Python, stores enriched observations in SQL Server, and provides interactive dashboards through Power BI DirectQuery.

| Asset | Data Frequency | Architecture | Visualization |
| :---: | :---: | :---: | :---: |
| BTC-USD | 1 Hour | ETL | DirectQuery |

## Key Features

- Automated financial data extraction from Yahoo Finance.
- Historical OHLCV data collection and preservation.
- RSI and MACD technical indicator computation.
- Automated market trend classification.
- Incremental data acquisition and SQL upsert operations.
- Duplicate prevention using a composite primary key.
- Hourly execution through Windows Task Scheduler.
- Execution monitoring and logging.
- Interactive financial dashboards with Power BI.
- Externalized database configuration.

---

## System Architecture

```mermaid
flowchart TD
    A["Yahoo Finance - BTC/USD"] --> B["Extract - Python"]
    B --> C["Raw CSV Data"]
    C --> D["Transform - Python"]
    D --> E["Enriched CSV Data"]
    E --> F["Load - SQL MERGE"]
    F --> G[("SQL Server - Finance BI")]
    G --> H["Power BI - DirectQuery"]

    I["Windows Task Scheduler"] -.-> J["Pipeline Orchestrator"]
    J -.-> B
    J -.-> D
    J -.-> F

    classDef source fill:#6001D2,color:#fff,stroke:#6001D2
    classDef python fill:#3776AB,color:#fff,stroke:#3776AB
    classDef storage fill:#CC2927,color:#fff,stroke:#CC2927
    classDef analytics fill:#F2C811,color:#111,stroke:#D4AC0D
    classDef automation fill:#00897B,color:#fff,stroke:#00897B
    classDef data fill:#64748B,color:#fff,stroke:#64748B

    class A source
    class B,D,F python
    class C,E data
    class G storage
    class H analytics
    class I,J automation
```

The architecture separates data acquisition, transformation, storage, orchestration and visualization into independent components.

---

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.11 | ETL pipeline development |
| Yahoo Finance | Financial market data source |
| yfinance | Historical data extraction |
| Pandas & NumPy | Data processing and technical indicators |
| PyODBC | SQL Server connectivity |
| Python-dotenv | Environment configuration |
| SQL Server | Financial data storage |
| SSMS | Database administration |
| Power BI | Business Intelligence and visualization |
| Windows Task Scheduler | Automated hourly execution |
| Git & GitHub | Version control and documentation |

---

## ETL Pipeline

### 01 - Extract

**Script:** `scripts/extract_data.py`

Retrieves hourly Bitcoin market data from Yahoo Finance.

The extracted dataset contains:

| Attribute | Description |
| --- | --- |
| Date | Observation timestamp |
| Open | Opening price |
| High | Highest price |
| Low | Lowest price |
| Close | Closing price |
| Volume | Trading volume |

New observations are combined with existing historical data to preserve continuity.

**Output:** `data/BTC_USD.csv`

### 02 - Transform

**Script:** `scripts/transform_data.py`

Processes and enriches financial data with technical indicators.

| Indicator | Description |
| --- | --- |
| RSI | Relative Strength Index |
| MACD | Moving Average Convergence Divergence |
| MACD Signal | MACD signal line |
| MACD Histogram | Difference between MACD and signal |
| Trend | Market trend classification |

Supported market classifications:

![Bullish](https://img.shields.io/badge/Trend-Bullish-2EA44F)
![Bearish](https://img.shields.io/badge/Trend-Bearish-DC3545)
![Neutral](https://img.shields.io/badge/Trend-Neutral-6C757D)
![Unknown](https://img.shields.io/badge/Trend-Unknown-lightgrey)

**Output:** `data/BTC_USD_enriched.csv`

### 03 - Load

**Script:** `scripts/load_data.py`

Loads enriched financial data into SQL Server using the SQL MERGE statement.

The loading strategy supports:

- Insertion of new observations.
- Updates of existing observations.
- Duplicate prevention.
- Transaction management.
- Update timestamp tracking.

The composite primary key consists of `Symbol` and `Date`.

### 04 - Orchestrate

**Script:** `scripts/main.py`

Coordinates the execution of the complete ETL pipeline.

```mermaid
flowchart LR
    A["main.py"] --> B["Extract"]
    B --> C["Transform"]
    C --> D["Load"]
    D --> E["SQL Server"]
```

Execution logs support pipeline monitoring and troubleshooting.

---

## Database Design

**Database:** `Finance_BI`

**Table:** `dbo.Financial_Data`

```mermaid
erDiagram
    FINANCIAL_DATA {
        varchar Symbol PK
        datetime2 Date PK
        float Open
        float High
        float Low
        float Close
        bigint Volume
        float RSI
        float MACD
        float MACD_Signal
        float MACD_Histogram
        varchar Trend
        datetime2 Updated_At
    }
```

The database schema is available in:

[`sql/create_database.sql`](sql/create_database.sql)

---

## Dashboard Preview

The Power BI report connects directly to SQL Server using DirectQuery.

### Market Overview

Provides an interactive overview of Bitcoin market performance, technical indicators and market trends.

![Market Overview](documentation/dashboard_market_overview.png)

**Main visualizations:**

- Latest Bitcoin price.
- Historical price evolution.
- Relative Strength Index.
- MACD and signal line.
- Market trend classification.
- Last update timestamp.
- Interactive date filtering.

### Bitcoin Trading Volume

Provides an overview of historical Bitcoin trading volume.

![Bitcoin Trading Volume](documentation/dashboard_trading_volume.png)

**Power BI report:**

[`Finance_BI_Dashboard.pbix`](powerbi/Finance_BI_Dashboard.pbix)

---

## Project Structure

```text
Finance_BI/
|
|-- scripts/
|   |-- extract_data.py
|   |-- transform_data.py
|   |-- load_data.py
|   |-- main.py
|   |-- test_connection.py
|
|-- sql/
|   |-- create_database.sql
|
|-- powerbi/
|   |-- Finance_BI_Dashboard.pbix
|
|-- documentation/
|   |-- dashboard_market_overview.png
|   |-- dashboard_trading_volume.png
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- README.md
```

The `data/`, `logs/` and `venv/` directories are maintained locally and excluded from version control.

---

## Installation and Configuration

### Prerequisites

- Windows
- Python 3.11
- SQL Server
- ODBC Driver 18 for SQL Server
- SQL Server Management Studio
- Power BI Desktop
- Git

### Step 1 - Clone the repository

```powershell
git clone https://github.com/saadechchahbi-maker/Finance_BI.git
cd Finance_BI
```

Repository access is required if the repository is private.

### Step 2 - Create a virtual environment

```powershell
python -m venv venv
```

### Step 3 - Install dependencies

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 4 - Create local directories

```powershell
New-Item -ItemType Directory -Force -Path data,logs
```

### Step 5 - Initialize the database

Open the following SQL script in SQL Server Management Studio and execute it:

```text
sql/create_database.sql
```

### Step 6 - Configure environment variables

```powershell
Copy-Item .env.example .env
```

Update the `.env` file according to your local SQL Server configuration.

```ini
SQL_SERVER=localhost\SQLEXPRESS
SQL_DATABASE=Finance_BI
SQL_DRIVER=ODBC Driver 18 for SQL Server
```

The database connection uses Windows Authentication.

### Step 7 - Test the database connection

```powershell
.\venv\Scripts\python.exe .\scripts\test_connection.py
```

### Step 8 - Execute the ETL pipeline

```powershell
.\venv\Scripts\python.exe .\scripts\main.py
```

### Step 9 - Open the Power BI report

Open:

```text
powerbi/Finance_BI_Dashboard.pbix
```

Update the SQL Server connection in Power BI Data Source Settings to match your local environment.

---

## Pipeline Automation

The ETL pipeline is configured for hourly execution using Windows Task Scheduler.

```mermaid
flowchart LR
    A["Hourly Trigger"] --> B["main.py"]
    B --> C["ETL Pipeline"]
    C --> D["SQL Server"]
    D --> E["Power BI"]
```

### Task Scheduler Configuration

| Parameter | Configuration |
| --- | --- |
| Task name | Finance_BI_Hourly |
| Frequency | Every 1 hour |
| Program | Absolute path to venv/Scripts/python.exe |
| Arguments | scripts/main.py |
| Start in | Project root directory |
| Retry interval | 5 minutes |
| Maximum retries | 3 |
| Concurrent instances | Disabled |

The scheduled task must be configured on each deployment machine.

---

## Performance and Validation

The following results were obtained during a successful local pipeline execution on December 6, 2026.

| Metric | Result |
| --- | ---: |
| Historical observations stored | 856 |
| Observations retrieved | 712 |
| Missing hourly observations detected | 0 |
| Extraction duration | 61.98 s |
| Transformation duration | 0.98 s |
| Loading duration | 2.24 s |
| Total execution time | 65.21 s |
| Pipeline status | Successful |

### Market Trend Distribution

| Market Trend | Observations | Percentage |
| --- | ---: | ---: |
| Bearish | 360 | 42.06% |
| Neutral | 253 | 29.56% |
| Bullish | 210 | 24.53% |
| Unknown | 33 | 3.86% |
| Total | 856 | 100% |

These results represent a specific validation run and are not permanent market statistics.

---

## Security and Portability

- Database configuration is externalized using environment variables.
- The local `.env` file is excluded from Git.
- An `.env.example` template is provided.
- Generated datasets and execution logs are excluded from version control.
- Python dependencies are documented in `requirements.txt`.
- SQL Server uses Windows Authentication.
- The database schema is provided as a reusable SQL script.

The local development configuration uses `TrustServerCertificate=yes`. Production deployments should use properly validated TLS certificates.

---

## Limitations

- Data extraction depends on Yahoo Finance availability.
- Internet connectivity is required.
- SQL Server must be accessible during pipeline execution.
- Power BI DirectQuery may require additional configuration for automatic visual refresh.
- GitHub hosts the source code but does not execute the local scheduled pipeline.
- Technical indicators are intended for analytical purposes and do not guarantee future market performance.

---

## Future Improvements

- Docker-based deployment.
- Cloud database integration.
- Centralized monitoring and alerting.
- Support for multiple financial assets.
- Advanced data quality validation.
- Automated testing and CI/CD.
- Predictive analytics and machine learning integration.

These features represent potential future extensions and are not part of the current implementation.

---

## Author

**SAAD ECHCHAHBI**

Academic Project - Business Intelligence & Data Engineering

[![GitHub](https://img.shields.io/badge/GitHub-saadechchahbi--maker-181717?style=for-the-badge&logo=github)](https://github.com/saadechchahbi-maker)

---

<div align="center">

**FINANCE BI**

From Financial Data to Business Insights.

Built with Python, SQL Server and Power BI.

</div>
