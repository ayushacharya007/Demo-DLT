# Demo DLT - Practicing DLT Features

A hands-on project for exploring and practicing [DLT (Data Load Tool)](https://dlthub.com/) features, demonstrating data pipeline capabilities with REST API ingestion and DuckDB as the destination.

## 📋 Project Overview

This project showcases various DLT features including:

- REST API data ingestion with authentication
- Multiple pagination strategies (page-based and single-page)
- Different write dispositions (merge, append, SCD Type 2)
- Schema evolution and contract management
- DuckDB as a fast, embedded analytical database

## 🛠️ Tech Stack

- **Python**: 3.12+
- **DLT**: 1.19.1+ (with DuckDB and workspace support)
- **DuckDB**: Embedded analytical database
- **Streamlit**: Data visualization (optional)
- **python-dotenv**: Environment variable management

## 📁 Project Structure

```
Demo DLT/
├── fastapi_pipeline.py      # Main REST API ingestion pipeline
├── duck_pipeline.py          # Simple demo pipeline with sample data
├── pyproject.toml           # Project dependencies
├── .env                     # Environment variables (not tracked)
├── .gitignore              # Git ignore rules
├── *.duckdb                # DuckDB database files (not tracked)
└── .venv/                  # Virtual environment (not tracked)
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher
- UV package manager (optional but recommended)

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd "Demo DLT"
   ```

2. **Set up virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   uv sync
   ```

4. **Configure environment variables**

   Create a `.env` file in the root directory:

   ```env
   BASE_URL=your_api_base_url
   username=your_username
   password=your_password
   ```

## 📊 Pipelines

### 1. FastAPI Pipeline (`fastapi_pipeline.py`)

A comprehensive REST API ingestion pipeline that demonstrates:

**Features:**

- **Authentication**: Uses username/password authentication
- **Multiple Resources**: Ingests 8 different endpoints
- **Pagination Strategies**:
  - Page-based pagination for transactional data (users, usages, subscriptions)
  - Single-page for reference data (plans, features, regions, etc.)
- **Write Dispositions**:
  - **SCD Type 2**: For users and subscriptions (maintains historical changes)
  - **Upsert**: For payment methods
  - **Merge**: Default for other resources
- **Schema Evolution**: Automatically adapts to schema changes

**Resources:**
| Resource | Endpoint | Primary Key | Pagination | Write Strategy |
|----------|----------|-------------|------------|----------------|
| users | `/users` | user_id | Page-based | SCD2 |
| usages | `/usages` | usage_id | Page-based | Merge |
| subscriptions | `/subscriptions` | subscription_id | Page-based | SCD2 |
| plans | `/plans` | plan_id | Single | Merge |
| features | `/plan-features` | feature_id | Single | Merge |
| regions | `/regions` | region_id | Single | Merge |
| referrals | `/referral-sources` | referral_source_id | Single | Merge |
| payment_methods | `/payment-methods` | payment_method_id | Single | Upsert |

**Run the pipeline:**

```bash
python fastapi_pipeline.py
```

### 2. Duck Pipeline (`duck_pipeline.py`)

A simple demonstration pipeline with sample nested data.

**Features:**

- Sample student data with nested course details
- Full refresh mode
- Append write disposition
- Schema evolution enabled

**Run the pipeline:**

```bash
python duck_pipeline.py
```

## 🔑 Key DLT Features Demonstrated

### 1. **REST API Source**

```python
from dlt.sources.rest_api import rest_api_source
```

Simplified REST API ingestion with built-in pagination and authentication support.

### 2. **Write Dispositions**

- **SCD Type 2** (`scd2`): Maintains complete history with validity columns

  ```python
  "write_disposition": {
    "disposition": "merge",
    "strategy": "scd2",
    "validity_column_names": ["valid_from", "valid_to"]
  }
  ```

- **Upsert**: Updates existing records or inserts new ones

  ```python
  "write_disposition": {
    "disposition": "merge",
    "strategy": "upsert"
  }
  ```

- **Append**: Adds new records without checking for duplicates
  ```python
  write_disposition="append"
  ```

### 3. **Schema Evolution**

```python
schema_contract={
  "tables": "evolve",
  "columns": "evolve",
  "data_type": "evolve"
}
```

Automatically adapts to schema changes in source data.

### 4. **Pagination Strategies**

- **Page Number Pagination**: For paginated endpoints

  ```python
  "paginator": {
    "type": "page_number",
    "base_page": 1
  }
  ```

- **Single Page**: For small reference tables
  ```python
  "paginator": {
    "type": "single_page"
  }
  ```

## 📊 Database Output

The pipelines generate DuckDB databases:

- `test_api_pipeline.duckdb`: Contains data from the FastAPI pipeline
- `demo_dlt_pipeline.duckdb`: Contains sample data from the duck pipeline

**View the data using Streamlit:**

```bash
    dlt pipeline {pipeline_name} show --streamlit
```

## 🎯 Learning Objectives

This project helps practice:

- [x] Setting up DLT pipelines
- [x] Configuring REST API sources
- [x] Implementing different pagination strategies
- [x] Using various write dispositions (SCD2, upsert, append)
- [x] Managing schema evolution
- [x] Working with DuckDB as a destination
- [x] Handling authentication in API pipelines
- [x] Performance monitoring and execution timing

## 📝 Notes

- DuckDB files (`.duckdb`) are gitignored and stored locally only
- Environment variables are managed via `.env` file (gitignored)
- The project uses schema evolution to handle API changes automatically
- SCD Type 2 tracking maintains historical data for users and subscriptions

## 🔗 Resources

- [DLT Documentation](https://dlthub.com/docs)
- [DuckDB Documentation](https://duckdb.org/docs/)
- [DLT REST API Source](https://dlthub.com/docs/dlt-ecosystem/verified-sources/rest_api)

## 📄 License

This is a practice/demo project for learning DLT features.
