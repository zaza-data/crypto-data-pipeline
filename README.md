
# Crypto Data Pipeline with Airflow

## Project Overview

This project implements an end-to-end data pipeline that extracts cryptocurrency data from an external API, transforms it, and loads it into a PostgreSQL database. The pipeline is orchestrated using Apache Airflow and runs automatically on a scheduled basis.

---

## Architecture

API (CoinGecko)
        ↓
Extraction (Python)
        ↓
Transformation (Pandas)
        ↓
Load (PostgreSQL)
        ↓
Orchestration (Airflow + Docker)


---

## Tech Stack

* Python
* Apache Airflow
* Docker & Docker Compose
* PostgreSQL
* Pandas
* Requests

---

## Pipeline Description

The pipeline performs the following steps:

1. **Extract**

   * Fetches cryptocurrency data (Bitcoin, Ethereum) from CoinGecko API

2. **Transform**

   * Converts data into structured format using Pandas
   * Adds timestamp for data tracking

3. **Load**

   * Inserts processed data into PostgreSQL database

4. **Orchestration**

   * Managed by Airflow DAG
   * Runs automatically every hour

---

## Project Structure

crypto_pipeline_dag/
├── dags/
│   └── crypto_dag.py
├── scripts/
    ├── sql/
        ├── create_database.sql
        └── create_table.sql
│   └── crypto_pipeline.py
├── logs/
├── config/
├── plugins/
├── .env
├── docker-compose.yaml
└── README.md


---

## How to Run the Project

### 1. Start Docker

bash
docker compose up


### 2. Access Airflow UI

Once the services are up and running, you can access the Airflow web interface at:
http://localhost:8080

* Username: defined in the .env file (default: airflow)
* Password: defined in the .env file (default: airflow)

You can customize these credentials by modifying the following variables in your .env file:

* _AIRFLOW_WWW_USER_USERNAME
* _AIRFLOW_WWW_USER_PASSWORD

PS : This setup is intended for local development only.

### 3. Run the DAG

* Activate the DAG 'crypto_pipeline'
* Trigger manually or wait for scheduled execution

---

## Database

* Database: crypto_db
* Table: crypto_prices

Example schema:

CREATE TABLE crypto_prices (
    id SERIAL PRIMARY KEY,
    crypto VARCHAR(50),
    price_eur DOUBLE PRECISION,
    volume_24h DOUBLE PRECISION,
    event_timestamp TIMESTAMP,
    ingestion_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


---

## Example Use Cases

* Track cryptocurrency price evolution over time
* Build dashboards (Power BI, etc.)
* Practice Data Engineering concepts
