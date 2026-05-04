# House Budget

A simple personal finance web app for tracking expenses and income with automatic categorization.

## Features

- Manual expense entry with automatic categorization
- Review and manually categorize uncategorized expenses
- Summaries by category and merchant
- Monthly budget summaries
- Simple web UI

## Tech Stack

- Backend: Python + FastAPI
- Database: PostgreSQL
- Frontend: HTML templates with Jinja2

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. The app uses SQLite by default. No additional database setup needed.

3. Initialize the database:
   ```bash
   python scripts/init_db.py
   ```

4. Run the app:
   ```bash
   uvicorn app.main:app --reload
   ```

5. Open http://localhost:8000 in your browser.

## API Endpoints

- `POST /expenses` - Create expense
- `GET /expenses` - List expenses
- `GET /expenses/needs-review` - List expenses needing review
- `PATCH /expenses/{id}/review` - Review expense
- `GET /summary/by-category` - Summary by category
- `GET /summary/by-merchant-category` - Summary by merchant and category
- `GET /summary/monthly?month=2024-04` - Monthly summary

## Usage

1. Add expenses via the Expenses page.
2. Check Needs Review for uncategorized items and assign categories.
3. View summaries on the Summary page.

## Categorization

Uses simple keyword matching. Add more keywords in `app/services/categorizer.py`.</content>
<parameter name="filePath">/home/enda/projects/house-budget/README.md