# EduNation Academy

A gamified educational platform for learning centers. Students earn coins, join groups, compete on leaderboards, and spend rewards in the shop. Teachers manage groups and award coins. Managers oversee operations. Admins have full system access.

## Tech Stack

- **Backend:** Python 3.12+, FastAPI, SQLAlchemy 2.0 async, PostgreSQL, Alembic, Pydantic v2, JWT, Argon2, Uvicorn
- **Frontend:** Vue 3, TypeScript, Vite, Pinia, Vue Router, Axios, Tailwind CSS

## Project Structure

```
project-root/
  backend/
    app/
      api/routes/
      api/dependencies/
      core/
      db/
      models/
      schemas/
      repositories/
      services/
      utils/
      main.py
    alembic/
    tests/
  frontend/
    src/
      components/
      pages/
      router/
      stores/
      services/
      composables/
      types/
      styles/
  README.md
  docker-compose.yml
```

## Environment Variables

### Backend (backend/.env)

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL async URL | postgresql+asyncpg://edunation:edunation_secret@localhost:5432/edunation |
| SECRET_KEY | JWT signing key | change-me-in-production |
| ACCESS_TOKEN_EXPIRE_MINUTES | Access token TTL | 30 |
| REFRESH_TOKEN_EXPIRE_DAYS | Refresh token TTL | 7 |
| CORS_ORIGINS | Allowed origins (comma-separated) | http://localhost:5173 |

### Frontend (frontend/.env.local)

| Variable | Description | Default |
|----------|-------------|---------|
| VITE_API_BASE_URL | Backend API URL | http://localhost:8000 |

## Running the Project

### Prerequisites

- Python 3.12+
- Node.js 18+
- PostgreSQL 15+
- npm or pnpm

### 1. Database Setup

Create a PostgreSQL database:

```sql
CREATE DATABASE edunation;
CREATE USER edunation WITH PASSWORD 'edunation_secret';
GRANT ALL PRIVILEGES ON DATABASE edunation TO edunation;
```

### 2. Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env if needed (DATABASE_URL, SECRET_KEY)

# Run migrations
alembic upgrade head

# Start server
uvicorn app.main:app --reload --host 0.0.0.0
```

Backend runs at **http://localhost:8000**

- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/api/health

### 3. Frontend

```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local if backend is on a different URL

npm run dev
```

Frontend runs at **http://localhost:5173**

### 4. Docker (Alternative)

```bash
# From project root
docker-compose up -d

# Backend: http://localhost:8000
# Frontend: http://localhost:5173
# PostgreSQL: localhost:5432
```

Note: Run migrations after PostgreSQL is healthy:

```bash
docker-compose exec backend alembic upgrade head
```

## Migrations

```bash
cd backend

# Create new migration
alembic revision -m "description"

# Upgrade to latest
alembic upgrade head

# Downgrade one revision
alembic downgrade -1
```

## Initial Data

The seed migration (002) creates:
- A default center: "EduNation Academy" (slug: edunation)
- Teacher policy: `teacher_daily_same_reason_limit` = 1

To create an admin user, register via the frontend or API with role `admin` (requires backend support for admin registration — or manually set role in DB).

## Testing

### Backend Tests

```bash
cd backend
pip install -r requirements.txt
pytest
```

Tests use SQLite for isolation. Health and auth flow are covered.

### Frontend

```bash
cd frontend
npm run build
```

## Roles & Access

| Role | Can do |
|------|--------|
| **Student** | View wallet, transactions, groups, leaderboards; join groups; shop; place orders; leave reviews |
| **Teacher** | Manage own groups; approve/reject enrollments; award coins to own students |
| **Manager** | Manage groups, products, orders; view students |
| **Admin** | Full access; manage users, policies, audit logs |

## API Endpoints

| Section | Endpoints |
|---------|-----------|
| Auth | POST /api/v1/auth/register, login, refresh, logout; GET /api/v1/auth/me |
| Users | GET/PATCH /api/v1/users/me; GET /api/v1/users, /users/:id |
| Groups | CRUD /api/v1/groups |
| Enrollments | POST /api/v1/enrollments; POST approve/:id, reject/:id |
| Awards | POST /api/v1/awards; GET /api/v1/awards/history |
| Wallet | GET /api/v1/wallet, /wallet/transactions |
| Products | CRUD /api/v1/products |
| Orders | POST /api/v1/orders; GET /api/v1/orders; POST approve, reject, complete, cancel |
| Reviews | POST /api/v1/reviews; GET /api/v1/reviews, /reviews/product/:id |
| Leaderboards | GET /api/v1/leaderboards/:period (daily, weekly, monthly, all-time) |
| Policies | GET/PATCH /api/v1/policies, /policies/:key |
| Audit | GET /api/v1/audit |
| System | GET /api/health, /api/ready |

## Design System

- **Primary:** Purple (#6D28D9, #4C1D95, #A78BFA)
- **Accent:** Green (#22C55E, #86EFAC) for success, coins, positive actions
- **Background:** #F8FAFC
- **Surface:** #FFFFFF

## License

MIT
