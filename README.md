# Med Tutoring

A web platform for chemistry tutoring, focused on preparing students for medical university admission exams.

The platform provides information about tutoring sessions, learning materials and teaching methods. Students will have their own accounts where they can access course materials and documents shared by the tutor.

## Features

### Public website
- Information about the tutor and teaching methods
- Organic and inorganic chemistry lessons
- Available tutoring options
- Student reviews and ratings
- Frequently asked questions
- WhatsApp and SMS contact options

### Student account
- Personal dashboard
- Access to learning materials based on school grade
- Access to documents assigned individually by the tutor
- Document preview and download
- Online tutoring sessions

### Admin account
- Student management
- Upload and manage learning materials
- Share documents with an entire class or individual students
- Manage reviews
- Manage online tutoring sessions

## Tech Stack

| Area | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | Angular |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Machine Learning | Scikit-learn |
| Containerization | Docker |

## Architecture

The project follows a Modular Monolith architecture.

The backend is organized around business modules, with a separation between business logic, data access and API endpoints.

The frontend uses a feature-based structure, with standalone Angular components and lazy-loaded routes.

Design patterns used:
- Repository Pattern
- Service / Use Case Pattern
- Dependency Injection
- Strategy Pattern

## Project Structure

```text
med-tutoring/
├── backend/
├── frontend/
├── infrastructure/
├── docs/
│   ├── architecture/
│   ├── requirements/
│   ├── mockups/
│   └── decisions/
├── ai/
├── docker-compose.yml
├── .env.example
├── AGENTS.md
└── README.md
```

## Development

The application is developed as a single repository containing both the backend and frontend.

Docker Compose is used to manage the development environment.

Additional documentation, architecture decisions and UI mockups are maintained in the `docs/` directory.

## Project Status

Work in progress.