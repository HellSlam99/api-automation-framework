# Python API Automation Framework

A professional API Automation Framework built using **Python**, **Pytest**, and **Requests**, following a layered architecture commonly used in enterprise automation frameworks.

This project demonstrates scalable API test automation practices including configuration management, reusable API clients, request models, fixtures, logging, retry mechanisms, schema validation, and automated reporting.

---

## Features

- Layered framework architecture
- Reusable HTTP client using `requests.Session`
- Configuration management using YAML
- Pydantic request models
- Pytest fixtures
- Authentication handling
- CRUD API automation
- JSON Schema validation
- Structured logging using Loguru
- Automatic retry mechanism
- Custom exception handling
- Faker-based dynamic test data
- HTML & Allure reporting
- Easy to extend for additional APIs

---

## Tech Stack

- Python 3.11+
- Pytest
- Requests
- Pydantic
- Faker
- Loguru
- JSONSchema
- Tenacity
- PyYAML
- Allure Report
- Pytest HTML Report

---

## Project Structure

```text
api-automation-framework/
│
├── api/
├── clients/
├── config/
├── constants/
├── data/
│   ├── schemas/
│   └── test_data/
├── exceptions/
├── fixtures/
├── logs/
├── models/
├── reports/
├── tests/
├── utils/
│
├── pytest.ini
├── requirements.txt
├── README.md
└── run_tests.py
```

---

## Framework Architecture

```
Tests
   │
Fixtures
   │
API Layer
   │
Base API
   │
API Client
   │
Requests Session
   │
REST API
```

---

## Test Coverage

### Authentication

- Generate authentication token
- Validate successful authentication
- Validate invalid credentials

### Booking

- Create Booking
- Get Booking
- Update Booking
- Partial Update Booking
- Delete Booking

### Response Validation

- Status Code Validation
- Response Time Validation
- JSON Schema Validation
- Response Body Validation

---

## Reports

The framework supports:

- Pytest HTML Report
- Allure Report
- Console Logging
- Request/Response Logging

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Navigate to the project

```bash
cd python-api-automation-framework
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run Tests

Run complete test suite

```bash
pytest
```

Run Authentication tests

```bash
pytest tests/auth
```

Run Booking tests

```bash
pytest tests/booking
```

Generate Allure Report

```bash
allure serve reports/allure-results
```

---

## Future Enhancements

- GitHub Actions CI/CD
- Docker Support
- Multiple Environment Execution
- API Performance Testing
- Service Layer Implementation
- Parallel Test Execution

---

## Learning Objectives

This project was developed to demonstrate practical implementation of:

- API Automation Framework Design
- Clean Code Principles
- Layered Architecture
- Reusable Components
- Enterprise Automation Practices
- Python Test Automation
- REST API Testing

---

## License

This project is created for educational and portfolio purposes.