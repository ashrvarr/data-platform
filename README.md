# Smart Data Platform

An end-to-end data platform combining ETL pipelines, backend APIs, analytics, and an AI-powered assistant.

---

## Overview

This project demonstrates a complete data engineering workflow:

* Extract data from external APIs
* Store raw snapshots for reproducibility
* Validate and transform data
* Load structured data into PostgreSQL
* Build analytics-ready data marts
* Expose data through a FastAPI backend
* Provide an AI assistant for querying data

---

## Architecture

External API → ETL Pipeline → PostgreSQL → FastAPI → Streamlit UI → AI Assistant

---

## Components

### 🔹 ETL Pipeline (`etl/`)

* Extracts product data from API
* Stores raw snapshots (`data/raw`)
* Validates data (no nulls, no negative prices, no duplicates)
* Loads data into PostgreSQL
* Builds analytics marts

### 🔹 Backend API (`backend/`)

* FastAPI application
* Provides endpoints for data access and analytics
* Connects directly to PostgreSQL

### 🔹 Frontend (`frontend/`)

* Streamlit dashboard
* Displays products and analytics
* Provides interactive UI for users

### 🔹 AI Assistant

* Allows users to query data using natural language
* Answers business questions using analytics tables

---

## Data Layers

### Raw Layer (`raw_products`)

* Stores original API data
* Used for audit and reproducibility

### Staging Layer (`stg_products`)

* Cleaned and standardized dataset

### Analytics Marts

* `mart_category_summary`
* `mart_price_band_summary`

---

## Features

* End-to-end ETL pipeline
* Data validation layer
* Pipeline run logging (`pipeline_runs`)
* Analytics API
* Interactive dashboard
* Natural language data assistant
* Dockerized multi-service system

---

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* Pandas
* SQLAlchemy
* Streamlit
* Docker

---

## Run the project

```bash
docker-compose up --build
```

### Services:

* API → http://localhost:8001/docs
* Dashboard → http://localhost:8501

---

## Example Questions (Assistant)

* Which category has the highest average price?
* How many premium products do we have?
* What is the biggest category?
* Show latest pipeline run

---

## Project Goal

This project demonstrates:

* ETL pipeline design
* Data modeling and warehousing concepts
* Backend API development
* Data validation and monitoring
* Building full data-driven systems