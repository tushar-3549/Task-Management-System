# Task Manager

A simple **Task Management System** built with **Django**, **Django REST Framework**, and **React**.  
The project demonstrates multi-database handling in Django, where user/auth data is stored in **Database–1** and task/business data is stored in **Database–2**.

---

## Features

- JWT-based authentication with login and token refresh
- Multi-database support:
  - `users_db.sqlite3` → Stores users and authentication data
  - `tasks_db.sqlite3` → Stores task/business data
- CRUD operations for tasks:
  - Create, Read, Update, Delete tasks
  - Tasks are linked to users via `user_id` (cross-database ForeignKey alternative)
- React frontend for task management
- RESTful API endpoints

---

## Tech Stack

- **Backend**: Django 4.x, Django REST Framework, Simple JWT
- **Frontend**: React 18, Axios
- **Databases**: SQLite (Multi-database)
- **Other Libraries**: Bootstrap 5, Corsheaders

---

## Project Structure

```
.
├── backend
│   ├── core
│   │   ├── asgi.py
│   │   ├── db_router.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── tasks
│   │   ├── migrations
│   │   │   ├── 0001_initial.py
│   │   │   ├── 0002_remove_task_user_task_user_id.py
│   │   │   └── __init__.py
│   │   ├── admin.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   └── views.py
│   ├── users
│   │   ├── migrations
│   │   │   ├── 0001_initial.py
│   │   │   └── __init__.py
│   │   ├── admin.py
│   │   ├── models.py
│   │   └── serializers.py
│   ├── .gitignore
│   ├── manage.py
│   └── requirements.txt
├── frontend
│   ├── public
│   │   └── index.html
│   ├── src
│   │   ├── pages
│   │   │   ├── Login.jsx
│   │   │   └── Tasks.jsx
│   │   ├── services
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── index.js
│   ├── .gitignore
│   ├── package.json
│   └── package-lock.json
├── .gitignore
└── README.md
```

## Installation

**Clone the Repository**
```bash
git clone https://github.com/tushar-3549/Task-Management-System
cd Task-Management-System
```

### Backend

1. Create virtual environment and activate:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations for both databases:
```bash
# For users DB
python manage.py migrate --database=default

# For tasks DB
python manage.py migrate --database=tasks_db
```

4. Create superuser (on default DB):
```bash
python manage.py createsuperuser
```

5. Run backend server:
```bash
python manage.py runserver
```

### Frontend

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Start frontend:
```bash
npm start
```

3. Open in browser:
```
http://localhost:3000
```

### API Endpoints 

| Endpoint              | Method    | Description                |
| --------------------- | --------- | -------------------------- |
| `/api/token/`         | POST      | Obtain JWT token           |
| `/api/token/refresh/` | POST      | Refresh JWT token          |
| `/api/tasks/`         | GET       | List tasks of current user |
| `/api/tasks/`         | POST      | Create a new task          |
| `/api/tasks/{id}/`    | PUT/PATCH | Update task                |
| `/api/tasks/{id}/`    | DELETE    | Delete task                |

### Multi-Database Handling

- Database Router `(db_router.py)` routes:

    - tasks app → tasks_db

    - users app → default (users_db)


### Screenshots

***Login Page***
![Login Page Screenshot](screenshots/login-page.png)

***Task List Page***
![Task List Page Screenshot](screenshots/task-list-page.png)