<div align="center">

# Invoice Billing System

### A simple, fast, and modern invoice management system built with Flask

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

Create professional invoices, manage customers and products, track payments, and print polished bills from one lightweight web application.

[![CI](https://github.com/kartickbiswas/Invoice_Billing_System/actions/workflows/ci.yml/badge.svg)](https://github.com/kartickbiswas/Invoice_Billing_System/actions/workflows/ci.yml)

[Features](#features) · [Architecture](#architecture) · [Quick Start](#quick-start) · [Configuration](#configuration) · [Deployment](#deployment) · [Contributing](#contributing)

</div>

---

## Overview

**Invoice Billing System** is a lightweight business billing application developed with Python and Flask. It is designed for small businesses and personal projects that need straightforward customer, product, and invoice management without complex infrastructure.

The application uses SQLite for local development and can be adapted to a hosted SQL database for production deployments.

## Features

| Area | Capabilities |
| --- | --- |
| **Dashboard** | View totals for customers, products, and invoices |
| **Company Profile** | Store business name, email, phone, address, and GST number |
| **Customers** | Add and remove customer records |
| **Products** | Manage names, descriptions, prices, and tax percentages |
| **Invoices** | Create multi-item invoices and assign a customer |
| **Tax Calculation** | Automatically calculate subtotal, tax, and grand total |
| **Invoice Status** | Track invoices as Pending, Completed, or Cancelled |
| **Printing** | Open a clean, print-ready invoice view |

## Technology Stack

- **Backend:** Python 3.10+ and Flask
- **Database:** SQLAlchemy with SQLite
- **Templates:** Jinja2
- **Frontend:** HTML, CSS, and vanilla JavaScript
- **Testing:** Python `unittest`
- **CI:** GitHub Actions
- **Deployment:** Vercel-compatible configuration

## Architecture

```mermaid
flowchart LR
    A[Browser] --> B[Flask routes]
    B --> C[Jinja templates]
    B --> D[SQLAlchemy models]
    D --> E[(SQLite database)]
    C --> F[Dashboard and print-ready invoices]
```

The application coordinates customer, product, company and invoice records through SQLAlchemy. Each invoice contains its associated line items and can be displayed in a dedicated print view.

## Project Structure

```text
invoice-billing-system/
├── .github/
│   └── workflows/
│       └── ci.yml             # Automated test workflow
├── templates/
│   ├── base.html              # Shared layout and navigation
│   ├── home.html              # Dashboard
│   ├── company.html           # Company profile
│   ├── customers.html         # Customer management
│   ├── products.html          # Product management
│   ├── invoice.html           # Invoice management
│   └── invoice_print.html     # Print-friendly invoice
├── tests/
│   └── test_app.py            # Application tests
├── app.py                     # Routes and database models
├── config.py                  # Environment configuration
├── requirements.txt           # Python dependencies
├── vercel.json                # Vercel deployment settings
├── .env.example               # Example environment variables
├── LICENSE                    # MIT license
└── README.md
```

## Quick Start

### Prerequisites

- Python 3.10 or newer
- `pip`
- A virtual environment tool such as `venv`

### 1. Clone the repository

```bash
git clone https://github.com/kartickbiswas/Invoice_Billing_System.git
cd Invoice_Billing_System
```

### 2. Create a virtual environment

<details>
<summary><strong>Linux or macOS</strong></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

</details>

<details>
<summary><strong>Windows — Command Prompt</strong></summary>

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

</details>

<details>
<summary><strong>Windows — PowerShell</strong></summary>

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

</details>

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure the application

Copy the environment example:

```bash
cp .env.example .env
```

Generate a secure Flask secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Set the generated value as `SECRET_KEY` in your environment or hosting platform. The `.env` file is ignored by Git and should never be committed.

### 5. Start the development server

```bash
flask --app app run --debug
```

Open **[http://127.0.0.1:5000](http://127.0.0.1:5000)** in your browser.

## Initial Setup

After starting the application:

1. Open **Company** and enter the business profile.
2. Add customer information under **Customers**.
3. Add products and tax percentages under **Products**.
4. Open **Invoices** to create an invoice.
5. Select the customer and one or more products.
6. Use **Print** to open the print-ready invoice.

## Configuration

| Variable | Required | Description | Default |
| --- | :---: | --- | --- |
| `SECRET_KEY` | Recommended | Secret key used by Flask for session security | Development-only fallback |
| `DATABASE_URL` | No | SQLAlchemy-compatible database connection URL | `sqlite:///database.db` |

Example:

```dotenv
SECRET_KEY=replace-with-a-long-random-secret
DATABASE_URL=sqlite:///database.db
```

For production, use a persistent database and set `DATABASE_URL` to a valid SQLAlchemy connection string.

## Testing

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

Compile the Python source before committing:

```bash
python -m compileall -q app.py config.py tests
```

## Deployment

### Vercel

The repository includes a `vercel.json` configuration:

1. Import the repository in Vercel.
2. Add `SECRET_KEY` in **Project Settings → Environment Variables**.
3. Deploy the project.

> [!IMPORTANT]
> SQLite storage is ephemeral on serverless platforms. For a production Vercel deployment, use a hosted persistent database such as PostgreSQL and set `DATABASE_URL` to its SQLAlchemy connection URL.

### Generic Server

For a traditional server, run the app through a WSGI-compatible server instead of Flask's development server:

```bash
gunicorn app:app
```

Install Gunicorn separately when needed:

```bash
python -m pip install gunicorn
```

## Data Safety

- Use regular backups if deploying SQLite.
- Never commit `.env`, API keys, database credentials, or private data.
- Review `.gitignore` before committing a database or virtual environment.
- Add authentication and authorization before exposing this application publicly.

## Limitations

This project is a focused billing prototype. It does not include:

- User authentication or role-based access control
- Payment gateway integration
- Invoice email delivery
- Recurring invoices
- Automated due-date reminders
- Multi-currency or multi-company support

These features can be added as the project grows.

## Contributing

Contributions, issue reports, and feature suggestions are welcome.

1. Fork the repository.
2. Create a focused feature branch:
   ```bash
   git checkout -b feature/your-feature
   ```
3. Make and test your changes.
4. Commit with a clear message.
5. Open a pull request.

Please keep changes focused and include tests for behavior that is fixed or introduced.

## Security

If you discover a security issue, do not disclose it publicly before a fix is available. Open a private security report through the repository's security tools or contact the maintainer directly.

## License

Distributed under the [MIT License](LICENSE).

---

<div align="center">

Built with Flask and Python.

</div>
