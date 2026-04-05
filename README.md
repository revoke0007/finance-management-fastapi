# 💰 Finance Management Backend (FastAPI)

## 📌 Overview

This project is a **backend system for managing financial records** with authentication, role-based access control, and analytics.

It supports:

* User management
* Financial record tracking (income/expense)
* Dashboard insights
* Secure APIs with role restrictions

---

## 🚀 Features

### 🔐 Authentication & Security

* JWT-based authentication
* Secure password hashing (bcrypt)
* Protected APIs using Bearer token

---

### 👥 Role-Based Access Control (RBAC)

| Role    | Permissions                          |
| ------- | ------------------------------------ |
| Viewer  | Access dashboard only                |
| Analyst | View records + dashboard             |
| Admin   | Full access (CRUD + user management) |

---

### 👤 User Management

* Create users
* Edit user details
* Assign/change roles
* Activate/deactivate users
* Delete users
* Fetch current user details (`/me`)

---

### 💰 Financial Records

* Create income/expense records
* Update records
* Soft delete records (not permanently removed)
* Filter records by type and category
* Pagination support

---

### 📊 Dashboard & Analytics

* Total income
* Total expenses
* Net balance
* Category-wise totals
* Monthly trends
* Recent activity

---

### 🔍 Filtering & Pagination

* Limit and offset based pagination
* Filter by type (income/expense)
* Filter by category

---

### 🗑️ Soft Delete

* Records are not permanently deleted
* Marked as `is_deleted = True`
* Excluded from all queries

---

### ⏱️ Rate Limiting

* Implemented using `slowapi`
* Prevents abuse of APIs
* Example:

  * Login: 5 requests/minute
  * Create record: 10 requests/minute

---

### 🧪 Testing

* Basic unit tests using `pytest`
* API testing with FastAPI TestClient

---

### 📘 API Documentation

* Auto-generated Swagger UI
* Accessible at:

```
http://127.0.0.1:8000/docs
```

---

## 🏗️ Tech Stack

* **Backend:** FastAPI
* **Database:** SQLite
* **ORM:** SQLAlchemy
* **Authentication:** JWT (python-jose)
* **Security:** Passlib (bcrypt)
* **Rate Limiting:** SlowAPI
* **Testing:** Pytest

---

## 📂 Project Structure

```
app/
 ├── main.py
 ├── database.py
 ├── models/
 ├── schemas/
 ├── routes/
 ├── utils/
 ├── middleware/
tests/
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```
git clone <your-repo-link>
cd project
```

---

### 2. Install Dependencies

```
pip install fastapi uvicorn sqlalchemy python-jose passlib[bcrypt] slowapi pytest
```

---

### 3. Run Server

```
uvicorn app.main:app --reload
```

---

### 4. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## 🔑 API Flow

### 1. Create User

POST `/users`

```
{
  "name": "Admin",
  "email": "admin@test.com",
  "password": "1234",
  "role": "admin"
}
```

---

### 2. Login

POST `/auth/login`

```
{
  "email": "admin@test.com",
  "password": "1234"
}
```

---

### 3. Authorize

Click **Authorize 🔒** and enter:

```
Bearer <your_token>
```

---

### 4. Use APIs

* `/records`
* `/dashboard/*`
* `/users`

---

## ⚠️ Notes

* SQLite is used for simplicity
* Delete `test.db` if schema changes
* JWT tokens expire after 2 hours

---

## 🔧 Future Improvements

* Full-text search
* Token blacklist for logout
* PostgreSQL integration
* Advanced analytics
* CI/CD pipeline

---

## 🎯 Conclusion

This project demonstrates:

* Backend API design
* Authentication and authorization
* Data validation and error handling
* Aggregation and analytics
* Scalable architecture

---

## 👨‍💻 Author

Hardeep Rohilla
