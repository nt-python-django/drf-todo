# DRF Todo Project

Bu loyiha Django REST Framework yordamida yaratilgan **Todo App** bo‘lib, foydalanuvchilar ro‘yxatdan o‘tishi, login qilish, todos yaratish, o‘zgartirish, o‘chirish va qidirish imkoniyatiga ega. **Category** lar global bo‘lib, faqat superuser tomonidan yaratiladi.

---

## 📦 Features

- User registration & login (JWT authentication)
- CRUD operations for todos
- Todo filtering by:
  - Status (`pending`, `in_progress`, `completed`)
  - Category
  - Name search
- Categories management (superuser only)
- Django admin panel optimizatsiya qilingan:
  - Todos filterlash va qidiruv
  - Users ro‘yxati va inline todos
  - Categories qidiruv
- DRF API endpoints tayyor va test qilinishi mumkin Postman orqali

---

## 🛠 Tech Stack

- Backend: Django 5, Django REST Framework
- Database: SQLite (default, oson test qilish uchun)
- Authentication: JWT (SimpleJWT)

---

## 📂 Project Structure

```

drf-todo/
│
├── accounts/          # Custom User model
├── categories/        # Categories model
├── todos/             # Todos model
├── drf_todo/          # Project settings
├── manage.py
├── requirements.txt
└── README.md

````

---

## ⚡ Setup

1. **Clone repository**

```bash
git clone <YOUR_REPO_URL>
cd drf-todo
````

2. **Virtual environment yaratish**

```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

3. **Requirements o‘rnatish**

```bash
pip install -r requirements.txt
```

4. **Migrations va Database**

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Superuser yaratish**

```bash
python manage.py createsuperuser
```

6. **Serverni ishga tushirish**

```bash
python manage.py runserver
```

* Backend endpoinlari: `http://127.0.0.1:8000/api/`

---

## 📝 API Endpoints (Postman orqali test qilish)

### Auth

| Method | Endpoint              | Description           |
| ------ | --------------------- | --------------------- |
| POST   | `/api/auth/register/` | Register new user     |
| POST   | `/api/auth/login/`    | Login & get JWT token |

### Todos

| Method | Endpoint           | Description                  |
| ------ | ------------------ | ---------------------------- |
| GET    | `/api/todos/`      | List todos + filter + search |
| POST   | `/api/todos/`      | Create new todo              |
| GET    | `/api/todos/{id}/` | Get single todo              |
| PATCH  | `/api/todos/{id}/` | Update partial todo          |
| PUT    | `/api/todos/{id}/` | Update full todo             |
| DELETE | `/api/todos/{id}/` | Delete todo                  |

### Categories (Superuser Only)

| Method    | Endpoint                | Description         |
| --------- | ----------------------- | ------------------- |
| GET       | `/api/categories/`      | List all categories |
| POST      | `/api/categories/`      | Create category     |
| GET       | `/api/categories/{id}/` | Get single category |
| PUT/PATCH | `/api/categories/{id}/` | Update category     |
| DELETE    | `/api/categories/{id}/` | Delete category     |

---

## 🔧 Notes

* **Category yaratish faqat superuserga ruxsat berilgan**
* Todos create/update/delete qilish uchun JWT token kerak
* Filterlash uchun query params ishlatiladi:

```
/api/todos/?status=pending
/api/todos/?category=1
/api/todos/?search=groceries
```

* Django admin panel orqali **userlar, todos va categories** ni boshqarish mumkin

---
