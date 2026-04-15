# Productivity API

A production-quality Flask backend API for a productivity application with full authentication and CRUD functionality.

## Features

- **User Authentication**: Secure signup/login with JWT tokens
- **Notes Management**: Full CRUD operations on notes
- **Pagination**: Paginated note listings with filtering
- **Data Isolation**: Users can only access their own data
- **Password Security**: Bcrypt password hashing

## Tech Stack

- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Bcrypt
- Flask-JWT-Extended
- Marshmallow

## Installation

### Using pip

```bash
pip install -r requirements.txt
```

### Database Setup

```bash
flask db init
flask db migrate
flask db upgrade
```

### Seed Database

```bash
python seed.py
```

## Running the Application

```bash
python app.py
```

Or using Flask CLI:

```bash
export FLASK_APP=app.py
flask run
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|--------------|
| POST | /auth/signup | Register new user | No |
| POST | /auth/login | Login user | No |
| DELETE | /auth/logout | Logout user | Yes |
| GET | /auth/me | Get current user | Yes |
| POST | /auth/refresh | Refresh access token | Yes |

### Notes

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|--------------|
| GET | /notes | List notes (paginated) | Yes |
| GET | /notes/<id> | Get single note | Yes |
| POST | /notes | Create note | Yes |
| PATCH | /notes/<id> | Update note | Yes |
| DELETE | /notes/<id> | Delete note | Yes |
| GET | /notes/stats | Get note statistics | Yes |

### Query Parameters

For `GET /notes`:

- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 10, max: 50)
- `category` (string): Filter by category
- `search` (string): Search in title and content

## Usage Examples

### Signup

```bash
curl -X POST http://localhost:5000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"username": "newuser", "email": "newuser@example.com", "password": "password123"}'
```

### Login

```bash
curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "password": "password123"}'
```

### Get Notes (with JWT)

```bash
curl -X GET http://localhost:5000/notes?page=1&per_page=10 \
  -H "Authorization: Bearer <access_token>"
```

### Create Note

```bash
curl -X POST http://localhost:5000/notes \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{"title": "New Note", "content": "Note content", "category": "personal"}'
```

## Seed Users

The seed file creates three test users:

| Username | Email | Password |
|----------|-------|----------|
| john_doe | john@example.com | password123 |
| jane_smith | jane@example.com | password123 |
| bob_wilson | bob@example.com | password123 |

## Project Structure

```
/project
├── app.py              # Main application
├── config.py           # Configuration
├── models.py           # Database models
├── seed.py             # Database seed script
├── requirements.txt   # Dependencies
├── routes/
│   ├── __init__.py
│   ├── auth.py        # Authentication routes
│   └── notes.py       # Notes CRUD routes
└── migrations/        # Database migrations
```

## Security Notes

- Passwords are hashed using Bcrypt
- JWT tokens expire after 24 hours
- Users can only access their own data
- Input validation on all endpoints
- SQL injection prevention via SQLAlchemy

## License

MIT