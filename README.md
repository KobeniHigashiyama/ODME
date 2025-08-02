# ODME - Department for Oversight of Mythological Entities

Mythological anomaly monitoring system for the Department for Oversight of Mythological Entities.


## Technology Stack

- **Python 3.10+**
- **FastAPI** - modern web framework with automatic OpenAPI documentation generation
- **SQLAlchemy 2.0** - async ORM for database operations
- **SQLite** - lightweight relational database with async support
- **Pydantic** - data validation and serialization
- **Alembic** - database migration management
- **aiosqlite** - async SQLite driver
- **greenlet** - async support for SQLAlchemy

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd for_fun
```

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux

```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the root directory:

```bash
# Database Configuration
DATABASE_URL=sqlite+aiosqlite:///./mythological_anomalies.db
SYNC_DATABASE_URL=sqlite:///./mythological_anomalies.db

# Application Configuration
APP_NAME=ODME API
APP_VERSION=1.0.0
DEBUG=True

# Server Configuration
HOST=0.0.0.0
PORT=8000

# Security
SECRET_KEY=
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Run database migrations

```bash
# Apply all migrations
alembic upgrade head

# Create new migration (if needed)
alembic revision --autogenerate -m ""
```

### 6. Run the application

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at: http://localhost:8000

## API Documentation

After starting the application, automatically generated documentation is available:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
for_fun/
├── app/
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py          # Async database configuration
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py            # SQLAlchemy models
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── schemas.py           # Pydantic schemas
│   ├── services/
│   │   ├── __init__.py
│   │   ├── crud_service.py      # Async CRUD operations
│   │   └── threat_calculator.py # Threat calculation logic
│   ├── routers/
│   │   ├── __init__.py
│   │   └── anomalies.py         # API endpoints
│   └── __init__.py
├── alembic/                     # Database migrations
│   ├── versions/                # Migration files
│   ├── env.py                   # Alembic environment
│   └── script.py.mako           # Migration template
├── main.py                      # Main application file
├── requirements.txt             # Dependencies
├── alembic.ini                  # Alembic configuration
├── .env                         # Environment variables
└── README.md                    # Documentation
```

## API Endpoints

### 1. POST /anomalies/ingest
Accepts new anomaly report.

**Example request:**
```bash
curl -X POST "http://localhost:8000/anomalies/ingest" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "Elemental",
    "location": "Black Lake, Sumava",
    "detection_time": "2025-01-24T22:15:00Z",
    "attributes": [
      {"key": "origin", "value": "Slavic"},
      {"key": "entity", "value": "WaterSpirit"},
      {"key": "aggressiveness", "value": "high"}
    ]
  }'
```

### 2. GET /anomalies
Gets list of anomalies with optional filtering.

**Example requests:**
```bash
# All anomalies
curl "http://localhost:8000/anomalies"

# Filter by category
curl "http://localhost:8000/anomalies?category=Elemental"

# Filter by minimum threat level
curl "http://localhost:8000/anomalies?min_threat=50"
```

### 3. GET /anomalies/summary
Provides summary overview for the main dashboard.

```bash
curl "http://localhost:8000/anomalies/summary"
```

### 4. GET /anomalies/{anomaly_id}
Gets detailed information about an anomaly.

```bash
curl "http://localhost:8000/anomalies/{anomaly_id}"
```

### 5. POST /anomalies/{anomaly_id}/reports
Adds agent report to an anomaly.

```bash
curl -X POST "http://localhost:8000/anomalies/{anomaly_id}/reports" \
  -H "Content-Type: application/json" \
  -d '{
    "agent_name": "John Novak",
    "report_summary": "Activity traces detected in the lake area"
  }'
```

### 6. POST /anomalies/{anomaly_id}/resolve
Marks anomaly as resolved.

```bash
curl -X POST "http://localhost:8000/anomalies/{anomaly_id}/resolve"
```

## Threat Level Calculation Logic

The system automatically calculates `threat_level` (threat level) from 0 to 100 based on:

### Base levels by category:
- **Ghost**: 30
- **Elemental**: 60
- **Shapeshifter**: 70
- **WaterSpirit**: 45
- **Demon**: 80
- **Rusalka**: 50
- **NoonWitch**: 75
- **Bogeyman**: 25

### Attribute multipliers:
- **aggressiveness**: low(0.8), medium(1.0), high(1.5), extreme(2.0)
- **size**: small(0.7), medium(1.0), large(1.3), huge(1.8)
- **intelligence**: primitive(0.6), average(1.0), high(1.4), genius(1.7)

### Bonuses for special attributes:
- **origin**: Slavic(+10), Germanic(+8), Celtic(+12), Ancient(+15)
- **entity**: WaterSpirit(+5), Demon(+20), NoonWitch(+15), Rusalka(+8)

## Database Migrations

The project uses Alembic for database migration management. See `migration_commands.md` for detailed commands.

### Quick migration commands:
```bash
# Apply all migrations
alembic upgrade head

# Create new migration
alembic revision --autogenerate -m "Description"

# Check current status
alembic current

# View migration history
alembic history
```

## Testing

For API testing you can use:

1. **Swagger UI** (http://localhost:8000/docs)
2. **curl** commands (examples above)
3. **Postman** or other API clients

### Example test scenario:

```bash
# 1. Create anomaly
curl -X POST "http://localhost:8000/anomalies/ingest" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "Demon",
    "location": "Devil'\''s Wall, Cesky Krumlov",
    "detection_time": "2025-01-24T22:15:00Z",
    "attributes": [
      {"key": "origin", "value": "Slavic"},
      {"key": "aggressiveness", "value": "extreme"},
      {"key": "intelligence", "value": "genius"}
    ]
  }'

# 2. Get list of anomalies
curl "http://localhost:8000/anomalies"

# 3. Get summary
curl "http://localhost:8000/anomalies/summary"
```

## Implementation Features

1. **Fully Async**: All database operations are asynchronous for better performance
2. **Clean Architecture**: Separated CRUD operations in dedicated service classes
3. **Transactionality**: Creating anomalies and their attributes happens in one transaction
4. **Validation**: All input data is validated through Pydantic schemas
5. **Error handling**: Detailed error messages with appropriate HTTP codes
6. **Automatic documentation**: OpenAPI/Swagger documentation is generated automatically
7. **Database migrations**: Alembic for version-controlled database schema changes
8. **Environment configuration**: Flexible configuration through environment variables
9. **Scalability**: Architecture allows easy addition of new features

## Development

### Adding new anomaly categories

Edit `BASE_THREAT_LEVELS` in `app/services/threat_calculator.py`:

```python
BASE_THREAT_LEVELS = {
    "Ghost": 30,
    "Elemental": 60,
    # Add new category here
    "NewCategory": 50,
}
```

### Adding new attributes

Edit `ATTRIBUTE_MULTIPLIERS` or `SPECIAL_BONUSES` in the same file.

### Database schema changes

1. Modify models in `app/models/models.py`
2. Create migration: `alembic revision --autogenerate -m "Description"`
3. Apply migration: `alembic upgrade head`

## License

This project was created as part of a test assignment. # ODME
