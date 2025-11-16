README_MD = """

# FastAPI MySQL Project

Production-ready FastAPI project with MySQL database, authentication, and best practices.

## Features

- ✅ **FastAPI** - Modern, fast web framework
- ✅ **MySQL** - Reliable relational database
- ✅ **SQLAlchemy 2.0** - Powerful ORM
- ✅ **Alembic** - Database migrations
- ✅ **JWT Authentication** - Secure token-based auth
- ✅ **Pydantic v2** - Data validation
- ✅ **Docker** - Containerization
- ✅ **Redis** - Caching (optional)
- ✅ **Pytest** - Testing framework

## Project Structure

```
fastapi-project/
├── app/
│   ├── api/          # API endpoints
│   ├── core/         # Core config & security
│   ├── crud/         # Database operations
│   ├── db/           # Database setup
│   ├── models/       # SQLAlchemy models
│   ├── schemas/      # Pydantic schemas
│   └── main.py       # Application entry point
├── tests/            # Unit tests
├── alembic/          # Database migrations
├── scripts/          # Utility scripts
└── docker-compose.yml
```

## Quick Start

### Option 1: Docker (Recommended)

1. Clone repository
2. Copy environment file:

   ```bash
   cp .env.example .env
   ```

3. Start services:

   ```bash
   docker-compose up --build
   ```

4. Initialize database:

   ```bash
   docker-compose exec app python scripts/init_db.py
   ```

5. Access API:
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc
   - Adminer: http://localhost:8080

### Option 2: Local Development

1. Install MySQL:

   ```bash
   # Ubuntu/Debian
   sudo apt install mysql-server

   # macOS
   brew install mysql
   ```

2. Create database:

   ```bash
   mysql -u root -p
   CREATE DATABASE fastapi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   exit
   ```

3. Setup Python environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # venv\\Scripts\\activate  # Windows
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Configure environment:

   ```bash
   cp .env.example .env
   # Edit .env with your MySQL credentials
   ```

6. Run migrations:

   ```bash
   alembic upgrade head
   ```

7. Initialize database:

   ```bash
   python scripts/init_db.py
   ```

8. Start server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# Show current revision
alembic current

# Show migration history
alembic history
```

## API Endpoints

### Authentication

- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login (get access token)
- `POST /api/v1/auth/test-token` - Test token validity

### Users

- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update current user
- `GET /api/v1/users/` - List all users (admin only)
- `GET /api/v1/users/{user_id}` - Get user by ID
- `DELETE /api/v1/users/{user_id}` - Delete user (admin only)

### Items

- `GET /api/v1/items/` - List user's items
- `POST /api/v1/items/` - Create new item
- `GET /api/v1/items/{item_id}` - Get item by ID
- `PUT /api/v1/items/{item_id}` - Update item
- `DELETE /api/v1/items/{item_id}` - Delete item

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/api/test_users.py

# Run with verbose output
pytest -v
```

## Default Credentials

After running `init_db.py`:

- **Email**: admin@example.com
- **Password**: admin123

**⚠️ Change these in production!**

## Environment Variables

Key variables in `.env`:

```env
# Database
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=fastapi_db

# Security
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30

# First Superuser
FIRST_SUPERUSER_EMAIL=admin@example.com
FIRST_SUPERUSER_PASSWORD=admin123
```

## Production Deployment

1. Update `.env` with production values
2. Change `SECRET_KEY` to a strong random string
3. Set `echo=False` in database engine
4. Use proper MySQL user (not root)
5. Enable HTTPS
6. Set up proper logging
7. Configure backup strategy

## Useful Commands

```bash
# Create superuser
python scripts/create_superuser.py

# Check database connection
python scripts/init_db.py

# Format code with black
black app/

# Lint with flake8
flake8 app/

# Type check with mypy
mypy app/
```

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

MIT License

## Support

For issues and questions:

- GitHub Issues: [your-repo/issues]
- Documentation: http://localhost:8000/docs
