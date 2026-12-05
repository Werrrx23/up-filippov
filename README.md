# TaskBox API — Менеджер задач (REST API)

Backend-сервис для управления персональными задачами на базе **Python 3.11+**, **FastAPI**, **SQLAlchemy 2.0** (SQLite), **Pydantic v2** и **Argon2**.

---

## Структура проекта

```text
up-filippov/
├── app/
│   ├── auth/         # Авторизация, сессии и токены (/api/auth/login, /api/auth/logout)
│   ├── tasks/        # Управление задачами (CRUD /api/tasks)
│   ├── users/        # Пользователи и регистрация (/api/users/register, /api/users/me)
│   ├── database.py   # Конфигурация SQLAlchemy и SQLite
│   └── main.py       # Точка входа FastAPI
├── .gitignore        # Исключения для Git
├── README.md         # Документация проекта
└── requirements.txt  # Зависимости Python
```

---

## Установка и запуск

1. **Клонируйте репозиторий и настройте окружение:**
   ```bash
   git clone https://github.com
   cd up-filippov
   python -m venv venv
   ```
2. **Активируйте виртуальное окружение и установите зависимости:**
   * Bash (Git Bash / Linux): `source venv/Scripts/activate` (или `source venv/bin/activate`)
   * PowerShell / CMD: `venv\Scripts\activate`
   ```bash
   pip install -r requirements.txt
   ```
3. **Запустите сервер:**
   ```bash
   uvicorn app.main:app --reload
   ```
   База данных `taskbox.db` создастся автоматически. Документация доступна по адресам:
   * Browser: `http://localhost:8000/docs`
   * Swagger UI: `http://127.0.0:8000`
   * ReDoc: `http://127.0.0`

---

## Основные эндпоинты API

| Метод | Путь | Авторизация | Коды ответа | Описание |
| :--- | :--- | :---: | :--- | :--- |
| `GET` | `/api/health` | Нет | `200` | Проверка работоспособности |
| `POST` | `/api/users/register` | Нет | `201`, `409`, `422` | Регистрация пользователя |
| `GET` | `/api/users/me` | Да | `200`, `401` | Профиль пользователя |
| `PATCH` | `/api/users/me` | Да | `200`, `401`, `409`, `422` | Изменение данных пользователя |
| `POST` | `/api/auth/login` | Нет | `200`, `401`, `422` | Вход в систему (Bearer / Cookie) |
| `POST` | `/api/auth/logout` | Да | `204`, `401` | Выход из системы |
| `POST` | `/api/tasks` | Да | `201`, `401`, `422` | Создание задачи |
| `GET` | `/api/tasks` | Да | `200`, `401`, `422` | Список задач (фильтры, поиск) |
| `GET` | `/api/tasks/{task_id}` | Да | `200`, `401`, `404`, `422` | Получение задачи по ID |
| `PATCH` | `/api/tasks/{task_id}` | Да | `200`, `401`, `404`, `422` | Обновление задачи |
| `DELETE` | `/api/tasks/{task_id}` | Да | `204`, `401`, `404`, `422` | Удаление задачи |

*Полные примеры cURL-запросов для тестирования регистрации, авторизации и работы с задачами вы можете разместить или посмотреть в полной версии документации.*
