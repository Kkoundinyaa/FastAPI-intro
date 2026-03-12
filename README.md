# Product Tracker

A full-stack product management application built with FastAPI and React. Supports full CRUD operations with a PostgreSQL database.

## Tech Stack

- **Backend:** FastAPI, SQLAlchemy, Pydantic
- **Frontend:** React, Axios
- **Database:** PostgreSQL

## Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL

### Database

1. Create a PostgreSQL database named `producydb`
2. Update the password in `database.py` — replace `YOUR_PASSWORD` with your PostgreSQL password

### Backend

```bash
python -m venv newenv
source newenv/bin/activate  # On Windows: newenv\Scripts\activate
pip install fastapi uvicorn sqlalchemy psycopg2-binary
uvicorn main:app --reload
```

The API runs at `http://localhost:8000`.

### Frontend

```bash
npm install
npm start
```

The app runs at `http://localhost:3000`.

## API Endpoints

| Method   | Endpoint          | Description              |
|----------|-------------------|--------------------------|
| `GET`    | `/`               | Welcome message          |
| `GET`    | `/products/`      | List all products        |
| `GET`    | `/products/{id}`  | Get a product by ID      |
| `POST`   | `/products/`      | Create a new product     |
| `PUT`    | `/products/{id}`  | Update a product (full)  |
| `PATCH`  | `/products/{id}`  | Update a product (partial) |
| `DELETE` | `/products/{id}`  | Delete a product         |
