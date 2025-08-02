# Alembic Migration Commands

## Basic Commands

### Creating New Migration
```bash
# Auto-generate migration based on model changes
alembic revision --autogenerate -m "Description of changes"

# Create empty migration for manual editing
alembic revision -m "Description of changes"
```

### Applying Migrations
```bash
# Apply all migrations up to the latest
alembic upgrade head

# Apply specific migration
alembic upgrade <revision_id>

# Apply migrations forward by specific number of steps
alembic upgrade +1

# Rollback migrations by specific number of steps
alembic downgrade -1

# Rollback all migrations
alembic downgrade base
```

### Viewing Migration Information
```bash
# Show current database version
alembic current

# Show migration history
alembic history

# Show detailed history
alembic history --verbose

# Show migrations that will be applied
alembic show <revision_id>
```

### Checking Status
```bash
# Check which migrations need to be applied
alembic check

# Show difference between current state and head
alembic diff
```

## Usage Examples

### 1. Adding New Table
1. Add model to `app/models/models.py`
2. Create migration: `alembic revision --autogenerate -m "Add new table"`
3. Apply migration: `alembic upgrade head`

### 2. Modifying Existing Table
1. Modify model in `app/models/models.py`
2. Create migration: `alembic revision --autogenerate -m "Modify table structure"`
3. Apply migration: `alembic upgrade head`

### 3. Rolling Back Changes
```bash
# Rollback last migration
alembic downgrade -1

# Rollback to specific version
alembic downgrade <revision_id>
```

## Important Notes

- Always review generated migrations before applying
- Make database backups before applying migrations
- Test migrations on test database before applying to production
- Use descriptive messages for migrations 