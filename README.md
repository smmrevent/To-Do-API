# To-Do API

REST API for task management built with FastAPI.

## Features

* JWT authentication
* Cookie-based authorization
* User registration and login
* Create tasks
* Get only your own tasks
* Update tasks
* Delete tasks
* PostgreSQL database
* SQLAlchemy ORM
* Alembic migrations

## Tech Stack

* Python 3.13
* FastAPI
* SQLAlchemy
* PostgreSQL
* Alembic
* JWT
* Passlib

## Installation

Clone the repository:

```bash
git clone https://github.com/your_username/To-Do-API.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your PostgreSQL database.

Run migrations:

```bash
alembic upgrade head
```

Start the server:

```bash
uvicorn main:app --reload
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

## Project Structure

```
.
├── routers/
├── models.py
├── schemas.py
├── auth.py
├── database.py
├── main.py
├── alembic/
└── README.md
```

## Current functionality

* Authentication using JWT
* Secure endpoints
* User task ownership
* Full CRUD for tasks
* Database migrations
