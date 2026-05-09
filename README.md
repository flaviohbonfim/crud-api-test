# User CRUD API

Async FastAPI CRUD API for managing users with SQLite.

## 🚀 Features

- **Create**: Register new users.
- **Read**: Retrieve a list of users or a specific user by ID.
- **Update**: Partially update user information.
- **Delete**: Remove users from the system.
- **Async**: Built with `asyncio`, `FastAPI`, and `SQLAlchemy` (async).

## 🛠️ Tech Stack

- **Language**: Python 3.12+
- **Framework**: FastAPI
- **Database**: SQLite (via `aiosqlite`)
- **ORM**: SQLAlchemy 2.0
- **Validation**: Pydantic
- **Dependency Management**: Poetry

## 📋 Prerequisites

- [Python 3.12+](https://www.python.org/downloads/)
- [Poetry](https://python-poetry.org/docs/#installation)

## ⚙️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd crud-api-test
   ```

2. **Install dependencies**:
   ```bash
   poetry install
   ```

3. **Run the application**:
   ```bash
   poetry run python main.py
   ```

The API will be available at `http://localhost:8000`.

## 📖 API Documentation

Once the server is running, you can access the interactive API documentation:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## 🛣️ Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/users/` | Create a new user |
| `GET`  | `/users/` | List all users |
| `GET`  | `/users/{id}` | Get user by ID |
| `PATCH`| `/users/{id}` | Update user details |
| `DELETE`| `/users/{id}` | Delete a user |
