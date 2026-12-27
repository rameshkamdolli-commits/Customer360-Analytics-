# Customer360 – Customer Churn & Revenue Risk Analytics

A beginner-friendly end-to-end Data Analyst portfolio project using Python, Pandas, MySQL, SQLAlchemy, Streamlit, and FastAPI.

## Honest dataset note
The included `generate_data.py` creates **synthetic practice data** with deliberately simulated churn patterns. It is not real telecom customer data and the results must not be presented as real-world company findings. For a stronger portfolio, later replace it with a public anonymized telecom churn dataset and document its source.

## Features
- Reproducible sample dataset (5,000 customers)
- Data cleaning and validation with Pandas
- CSV-to-MySQL import
- SQL churn and contract analysis
- Python analytics summary
- Streamlit dashboard
- FastAPI endpoints for health, customer records, and analytics summary

## Requirements
- Python 3.11 or 3.12 recommended
- MySQL Server 8.x and MySQL Workbench (Workbench is the GUI; Server runs the database)
- VS Code

## Windows PowerShell setup

Run these commands from the project root folder:

1. Create and activate virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. Configure MySQL:
   - Start MySQL Server.
   - Copy `.env.example` to `.env`.
   - Edit `.env` and enter your MySQL username and password.
   - The MySQL account needs permission to create the `customer360` database.
   - Do not upload `.env` to GitHub.

4. Generate sample data:
   ```powershell
   python generate_data.py
   ```

5. Clean the data:
   ```powershell
   python -m src.data_cleaning
   ```

6. Load data into MySQL:
   ```powershell
   python -m src.data_loader
   ```

7. Run the analytics report:
   ```powershell
   python -m src.analysis
   ```

8. Launch Streamlit dashboard:
   ```powershell
   streamlit run dashboard.py
   ```
   Open the local URL Streamlit prints, usually `http://localhost:8501`.

9. Launch API in a second terminal:
   ```powershell
   uvicorn src.api:app --reload
   ```
   Open `http://127.0.0.1:8000/docs` to test the API.

## API endpoints
- `GET /health` – API and MySQL health check
- `GET /customers?limit=100` – sample customer records (limit 1–1000)
- `GET /analytics/summary` – summary KPIs and contract analysis

## MySQL test
```sql
USE customer360;
SELECT COUNT(*) FROM customers;
SELECT * FROM customers LIMIT 10;
```

## Common issues
- `Access denied`: confirm MySQL username/password in `.env`.
- `Can't connect`: start MySQL Server and check port 3306.
- `No module named src`: run commands from the project root and use `python -m src.data_cleaning`.
- `customers table doesn't exist`: run generate, clean, and load steps in order.
- Password has special characters: this project uses SQLAlchemy `URL.create`, which safely handles them.
- `streamlit` not recognized: activate `.venv` and use `python -m streamlit run dashboard.py`.
- `.env` missing: copy `.env.example` to `.env` and fill credentials.

## Interview explanation
Customer360 analyzes customer churn and customer segments. Python/Pandas handles cleaning and exploratory analysis, MySQL stores structured customer records and supports SQL aggregation, SQLAlchemy connects Python to MySQL, Streamlit presents KPIs in an interactive dashboard, and FastAPI exposes analytics as API endpoints. The current dataset is synthetic; explain that clearly in interviews.
