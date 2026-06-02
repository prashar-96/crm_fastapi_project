# CRM FastAPI Project

A Customer Relationship Management (CRM) backend application built using FastAPI, PostgreSQL, SQLAlchemy, Alembic, JWT Authentication, Docker, and Redis.

---

# Features

* JWT Authentication
* Customer Management
* Lead Management
* Dashboard Analytics
* Password Reset via Email
* PostgreSQL Database
* Alembic Migrations
* Redis Caching
* Docker Support
* Swagger API Documentation

---

# Tech Stack

* Python 3.12
* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* Redis
* Docker
* Docker Compose
* JWT

---

# Project Structure

```text
crm_fastapi/
│
├── app/
│   ├── auth/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── database.py
│   ├── redis_client.py
│   └── main.py
│
├── alembic/
├── scripts/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env
```

---

# Clone Repository

```bash
git clone https://github.com/prashar-96/crm_fastapi_project.git

cd crm_fastapi_project
```

---

# Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate Virtual Environment

```bash
venv\Scripts\activate
```

Deactivate

```bash
deactivate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Create Environment Variables

Create a file named:

```text
.env
```

Add the following:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/crm_db

SECRET_KEY=mysecretkey

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30

MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password

MAIL_FROM=your_email@gmail.com

MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com

MAIL_STARTTLS=True
MAIL_SSL_TLS=False
```

---

# PostgreSQL Setup

Create Database

```sql
CREATE DATABASE crm_db;
```

Verify Connection:

```bash
psql -U postgres -d crm_db
```

---

# Run Alembic Migrations

Create Migration

```bash
alembic revision --autogenerate -m "Initial Migration"
```

Apply Migration

```bash
alembic upgrade head
```

---

# Run Application Locally

```bash
uvicorn app.main:app --reload
```

Application:

```text
http://localhost:8000
```

Swagger UI:

```text
http://localhost:8000/docs
```

ReDoc:

```text
http://localhost:8000/redoc
```

---

# Docker Setup

Build and Run

```bash
docker compose up -d --build
```

Check Running Containers

```bash
docker compose ps
```

View Logs

```bash
docker logs -f crm-api
```

Stop Containers

```bash
docker compose down
```

---

# Redis Setup

Redis container starts automatically through Docker Compose.

Check Redis:

```bash
docker compose exec redis redis-cli
```

Ping Redis:

```bash
PING
```

Expected Output:

```text
PONG
```

---

# Dashboard Cache

Endpoint:

```http
GET /dashboard/stats
```

Redis Cache Key:

```text
dashboard_stats
```

Cache TTL:

```text
60 seconds
```

---

# Git Workflow

Create Feature Branch

```bash
git checkout -b feature/new-feature
```

Commit Changes

```bash
git add .
git commit -m "Added new feature"
```

Push Branch

```bash
git push origin feature/new-feature
```

Create Pull Request and Merge into develop branch.

---

# Author

Deepak Prashar

GitHub:
https://github.com/prashar-96

Email:
[deepakprasar12@gmail.com](mailto:deepakprasar12@gmail.com)
