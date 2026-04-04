# 💰 Finance Data Processing Backend (FastAPI)

## 📌 Overview

This project is a **backend system for managing financial data** with secure authentication and role-based access control.

It allows users to:

* Register and login
* Manage financial records (income/expense)
* View analytics and summaries
* Access data based on their role

---

## 🚀 Features

### 🔐 Authentication

* JWT-based login system
* Secure password hashing (bcrypt)
* Token-based protected APIs

---

### 👥 Role-Based Access Control (RBAC)

| Role    | Access                |
| ------- | --------------------- |
| Admin   | Create + Read records |
| Analyst | Read-only access      |
| Viewer  | Dashboard only        |

---

### 💰 Financial Records

* Add income/expense records
* Filter by type and category
* Pagination support

---

### 📊 Analytics APIs

#### 1. Dashboard Summary

* Total income
* Total expense
* Net balance

#### 2. Category-wise Summary

* Aggregation by category

#### 3. Monthly Trends

* Month-wise totals

---

## 🏗️ Tech Stack

* **Backend:** FastAPI
* **Database:** SQLite
* **ORM:** SQLAlchemy
* **Authentication:** JWT (python-jose)
* **Security:** Passlib (bcrypt)

---

## 📂 Project Structure

```
app/
 ├── main.py
 ├── database.py
 ├── models/
 │    ├── user.py
 │    ├── record.py
 ├── schemas/
 │    ├── user.py
 │    ├── record.py
 │    ├── auth.py
 ├── routes/
 │    ├── users.py
 │    ├── records.py
 │    ├── auth.py
 │    ├── dashboard.py
 ├── utils/
 │    ├── security.py
 │    ├── auth.py
 ├── middleware/
 │    ├── role.py
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd project
```

---

### 2. Install dependencies

```
pip install fastapi uvicorn sqlalchemy python-jose passlib[bcrypt]
```

---

### 3. Run the server

```
uvicorn app.main:app --reload
```

---

### 4. Open API docs

```
http://127.0.0.1:8000/docs
```

---

## 🔑 API Usage Flow

### Step 1: Create User

**POST** `/users`

```
{
  "name": "Admin",
  "email": "admin@test.com",
  "password": "1234",
  "role": "admin"
}
```

---

### Step 2: Login

**POST** `/auth/login`

```
{
  "email": "admin@test.com",
  "password": "1234"
}
```

Response:

```
{
  "access_token": "..."
}
```

---

### Step 3: Authorize

Click **Authorize 🔒** in Swagger and enter:

```
Bearer YOUR_TOKEN
```

---

### Step 4: Use Protected APIs

* `POST /records`
* `GET /records`
* `GET /dashboard/summary`
* `GET /dashboard/category`
* `GET /dashboard/trends`

---

## 📊 Example Responses

### Dashboard Summary

```
{
  "income": 80000,
  "expense": 20000,
  "balance": 60000
}
```

---

### Category Summary

```
{
  "salary": 80000,
  "food": 5000
}
```

---

### Monthly Trends

```
[
  { "month": "2026-04", "total": 80000 }
]
```

---

## 🔍 Query Parameters (GET /records)

| Parameter | Description        |
| --------- | ------------------ |
| limit     | Number of records  |
| offset    | Skip records       |
| type      | income / expense   |
| category  | Filter by category |

---

## ⚠️ Assumptions

* SQLite used for simplicity
* JWT tokens expire after 2 hours
* Each user accesses only their own records

---

## 🔧 Improvements (Future Scope)

* Pagination metadata
* Category charts
* Docker deployment
* Unit testing
* PostgreSQL migration

---

## 🎯 Conclusion

This project demonstrates:

* Backend system design
* Secure authentication
* Role-based authorization
* Data aggregation and analytics

---

## 👨‍💻 Author

Hardeep Rohilla
