# Employee Search API

## Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)
- PostgreSQL 15+ (if running without Docker)

## Quick Start

### Using Docker Compose (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd assignment
```

2. Copy environment variables:
```bash
cp .env.example .env
```

3. Start the services:
```bash
docker-compose up -d
```

4. The API will be available at:
- API: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up PostgreSQL and update `.env` with connection details

3. Run the application:
```bash
python manage.py runserver
```

## Testing

Run tests with pytest:

```bash
# Unit tests
python3 manage.py test <some_app>
```


## Performance

The API is designed to handle millions of records efficiently:

- **Connection Pooling**: Async connection pool with configurable size
- **Caching**: LRU cache for search results and configurations
- **Pagination**: Efficient offset-based pagination
- **Rate Limiting**: Prevents abuse and ensures fair usage

## Security

- **Multi-tenancy**: Complete data isolation between organizations
- **Input Validation**: Comprehensive request validation
- **SQL Injection Prevention**: Parameterized queries
- **Rate Limiting**: Per-tenant request limits
- **CORS**: Configurable CORS policies

### Docker Production Build

```bash
docker compose build
docker compose up
```
