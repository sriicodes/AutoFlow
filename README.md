# AutoFlow | Business Automation System

A Python-based business order automation system built with **FastAPI, SQLite, and HTML/CSS/JavaScript**. The application automates order processing through configurable business rules, validates incoming data, stores order records, and provides an interactive dashboard for operational monitoring and reporting.

## Overview

Manual order processing often involves repetitive validation, calculations, record management, and report preparation. This project demonstrates how these activities can be streamlined through a structured business automation workflow.

The system processes orders, applies business rules, calculates order totals and approval levels, stores transaction records, and presents operational insights through a dashboard.

## Features

- **Automated Order Processing:** Processes customer orders using a Python-based business rules engine.
- **Input Validation:** Validates order details and handles invalid inputs.
- **Configurable Business Rules:** Uses JSON-based rules for order processing decisions.
- **Automated Calculations:** Calculates subtotals, taxes, and final order amounts.
- **Approval Classification:** Assigns approval levels based on configured business rules.
- **Database Management:** Stores and retrieves order records using SQLite.
- **Interactive Dashboard:** Displays order statistics, processing metrics, and order history.
- **Category Analytics:** Summarizes order activity and revenue by product category.
- **Warehouse Analytics:** Provides warehouse-wise order and revenue summaries.
- **Performance Monitoring:** Tracks successful and failed processing requests and average processing time.
- **CSV Reporting:** Exports order records, category summaries, and warehouse summaries.
- **Logging:** Records application events and processing failures.
- **Automated Testing:** Includes unit, API, database, and browser UI tests using Pytest and Playwright.

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Business Logic | Python, JSON |
| API Testing | Pytest, FastAPI TestClient |
| UI Testing | Playwright |
| Server | Uvicorn |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[Order Form] --> B[FastAPI Application]
    B --> C[Input Validation]
    C --> D[Business Rules Engine]
    D --> E[Order Calculations]
    E --> F[SQLite Database]
    F --> G[Analytics and Metrics]
    G --> H[Interactive Dashboard]
    G --> I[CSV Reports]
    B --> J[Logging and Error Handling]
```

## Order Processing Workflow

1. User submits an order through the web form.
2. FastAPI receives the order request.
3. Input validation checks the submitted data.
4. The business rules engine evaluates the order.
5. The system calculates subtotal, tax, and final amount.
6. An approval level is assigned according to configured rules.
7. The processed order is stored in SQLite.
8. Dashboard analytics and reports reflect the stored data.

## Project Structure

```text
Business_Automation_System/
│
├── app/
│   ├── main.py              # FastAPI application and API endpoints
│   ├── engine.py            # Business rules and order processing
│   ├── rules.json           # Configurable business rules
│   ├── validator.py         # Input validation
│   ├── database.py          # SQLite database operations
│   ├── metrics.py           # Performance metrics tracking
│   ├── benchmark.py         # Order processing benchmark
│   ├── index.html           # Order submission interface
│   └── dashboard.html       # Analytics and reporting dashboard
│
├── tests/
│   ├── test_engine.py       # Business logic tests
│   ├── test_database.py     # Database tests
│   ├── test_api.py          # API tests
│   └── test_ui.py           # Browser UI tests
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sriicodes/Business-Automation-System.git
cd Business-Automation-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
uvicorn app.main:app --reload
```

### 6. Access the application

| Resource | URL |
|---|---|
| Order Form | http://127.0.0.1:8000/form |
| Dashboard | http://127.0.0.1:8000/dashboard |
| API Documentation | http://127.0.0.1:8000/docs |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application home |
| GET | `/form` | Order submission form |
| POST | `/orders` | Process and save an order |
| GET | `/orders` | Retrieve order records |
| GET | `/metrics` | Retrieve processing metrics |
| GET | `/dashboard` | Access the dashboard |
| GET | `/analytics/categories` | Retrieve category analytics |
| GET | `/analytics/warehouses` | Retrieve warehouse analytics |
| GET | `/export/orders` | Export order records |
| GET | `/export/categories` | Export category report |
| GET | `/export/warehouses` | Export warehouse report |

## Testing

The project includes automated tests covering business logic, database operations, API behavior, and browser interactions.

Run the complete test suite:

```bash
python -m pytest -v
```

### Test Results

**22 tests passed**

| Test Category | Tests Passed |
|---|---:|
| Business Logic | 10 |
| Browser UI (Playwright) | 4 |
| Database | 3 |
| API | 5 |
| **Total** | **22** |

## Performance Benchmarking

The project includes a benchmark module to measure the execution performance of the in-memory order processing engine across 1,000 orders.

The benchmark focuses on business logic execution and does not represent end-to-end API or database throughput.

## Key Learning Outcomes

- Designing REST APIs using FastAPI.
- Implementing configurable business rules and validation.
- Working with relational databases and SQL operations.
- Building operational dashboards and data summaries.
- Generating CSV reports for business reporting.
- Implementing logging, error handling, and performance tracking.
- Writing automated tests for backend logic, APIs, databases, and browser interfaces.
- Managing source code and project versions using Git and GitHub.

## Future Improvements

- Integration with external enterprise systems and APIs.
- Authentication and role-based access control.
- Advanced filtering and date-wise reporting.
- Deployment with production-ready configuration.
- Additional business workflow automation.

## Author

**Srishti Sinha**

B.Tech — Computer Science and Engineering

[GitHub Repository](https://github.com/sriicodes/Business-Automation-System)

---

*Built as a practical project to explore business process automation, backend application development, analytics, and reporting.*
