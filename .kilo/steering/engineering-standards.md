# Engineering Standards

## Overview
Comprehensive engineering standards ensuring code quality, maintainability, and operational excellence across the Cortex project.

## Infrastructure Standards

### Docker Compose Principle
All local dependencies MUST run via Docker Compose. No manual installations allowed as development prerequisites.

#### Permitted Services
- PostgreSQL (database)
- Redis (cache and session store)
- pgvector (vector similarity search)
- MinIO (object storage)
- Ollama (local LLM execution)
- Qdrant (vector database)
- OpenTelemetry Collector (observability)
- Grafana (visualization)
- Prometheus (metrics)

#### Service Requirements
1. **Dedicated Containers**: Each dependency in its own container
2. **Healthchecks**: Every service must have healthcheck configured
3. **Persistent Volumes**: Data persistence when applicable
4. **Environment Variables**: All configuration via environment variables
5. **No Hardcoded Values**: Configuration externalized
6. **Network Isolation**: Services isolated by Docker networks
7. **Compose Files**: Separate files for dev, test, and observability

#### Directory Structure
```
docker/
├── compose.dev.yml
├── compose.test.yml
├── compose.observability.yml
├── .env.dev
├── .env.test
└── .env.observability
```

#### Engineering Criteria for New Dependencies
When proposing a new technology, answer:
- Does official container exist?
- Is Docker Compose supported?
- Is healthcheck available?
- Is persistence supported?
- Is backup strategy defined?

If no to any, provide technical justification.

#### Agent Rule for Dependencies
When identifying new local dependency:
1. Propose the dependency
2. Explain the necessity
3. Update official stack documentation
4. Create Docker Compose configuration
5. Document integration approach

No local dependency without Docker Compose strategy.

### Docker Compose Configuration

#### Development Compose
```yaml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    container_name: cortex-postgres-dev
    environment:
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    ports:
      - "${POSTGRES_PORT}:5432"
    volumes:
      - postgres-dev-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - cortex-dev

  redis:
    image: redis:7-alpine
    container_name: cortex-redis-dev
    ports:
      - "${REDIS_PORT}:6379"
    volumes:
      - redis-dev-data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 5
    networks:
      - cortex-dev

  qdrant:
    image: qdrant/qdrant:latest
    container_name: cortex-qdrant-dev
    ports:
      - "${QDRANT_PORT}:6333"
    volumes:
      - qdrant-dev-data:/qdrant/storage
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:6333/health"]
      interval: 30s
      timeout: 10s
      retries: 5
    networks:
      - cortex-dev

volumes:
  postgres-dev-data:
  redis-dev-data:
  qdrant-dev-data:

networks:
  cortex-dev:
    driver: bridge
```

#### Test Compose
```yaml
version: '3.8'

services:
  postgres-test:
    image: postgres:15-alpine
    container_name: cortex-postgres-test
    environment:
      POSTGRES_DB: ${TEST_POSTGRES_DB}
      POSTGRES_USER: ${TEST_POSTGRES_USER}
      POSTGRES_PASSWORD: ${TEST_POSTGRES_PASSWORD}
    ports:
      - "${TEST_POSTGRES_PORT}:5432"
    volumes:
      - postgres-test-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${TEST_POSTGRES_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - cortex-test

  redis-test:
    image: redis:7-alpine
    container_name: cortex-redis-test
    ports:
      - "${TEST_REDIS_PORT}:6379"
    volumes:
      - redis-test-data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 5
    networks:
      - cortex-test

volumes:
  postgres-test-data:
  redis-test-data:

networks:
  cortex-test:
    driver: bridge
```

#### Observability Compose
```yaml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:latest
    container_name: cortex-prometheus
    ports:
      - "${PROMETHEUS_PORT}:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus-data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
    networks:
      - cortex-observability

  grafana:
    image: grafana/grafana:latest
    container_name: cortex-grafana
    ports:
      - "${GRAFANA_PORT}:3000"
    volumes:
      - grafana-data:/var/lib/grafana
    environment:
      GF_SECURITY_ADMIN_USER: ${GRAFANA_ADMIN_USER}
      GF_SECURITY_ADMIN_PASSWORD: ${GRAFANA_ADMIN_PASSWORD}
    networks:
      - cortex-observability

  otel-collector:
    image: otel/opentelemetry-collector:latest
    container_name: cortex-otel-collector
    ports:
      - "${OTEL_PORT}:4317"
    volumes:
      - ./otel-collector.yml:/etc/otelcol-contrib/config.yaml
    command: ["--config=/etc/otelcol-contrib/config.yaml"]
    networks:
      - cortex-observability

volumes:
  prometheus-data:
  grafana-data:

networks:
  cortex-observability:
    driver: bridge
```

## Python Conventions

### Project Structure
```
src/
├── cortex/
│   ├── __init__.py
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── goal_management/
│   │   │   ├── __init__.py
│   │   │   ├── models/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── goal.py
│   │   │   │   └── goal_progress.py
│   │   │   ├── repositories/
│   │   │   │   ├── __init__.py
│   │   │   │   └── goal_repository.py
│   │   │   ├── services/
│   │   │   │   ├── __init__.py
│   │   │   │   └── goal_service.py
│   │   │   └── events/
│   │   │       ├── __init__.py
│   │   │       └── goal_events.py
│   │   ├── habit_formation/
│   │   ├── user_profile/
│   │   ├── coaching/
│   │   ├── agents/
│   │   ├── analytics/
│   │   └── integration/
│   ├── application/
│   │   ├── __init__.py
│   │   ├── services/
│   │   ├── use_cases/
│   │   └── orchestration/
│   ├── infrastructure/
│   │   ├── __init__.py
│   │   ├── persistence/
│   │   ├── messaging/
│   │   ├── api/
│   │   └── observability/
│   └── presentation/
│       ├── __init__.py
│       ├── api/
│       │   ├── __init__.py
│       │   ├── routes/
│       │   └── schemas/
│       └── graphql/
├── tests/
│   ├── unit/
│   │   ├── domain/
│   │   ├── application/
│   │   └── infrastructure/
│   ├── integration/
│   │   ├── api/
│   │   └── repositories/
│   └── e2e/
│       └── scenarios/
├── pyproject.toml
└── README.md
```

### Code Style

#### Formatting
- Use Black for code formatting
- Target line length: 100 characters
- Use double quotes for strings
- No trailing whitespace

#### Type Hints
- All functions must have type hints
- Use typing module for complex types
- Use `Optional[T]` for nullable values
- Use `List[T]`, `Dict[K, V]` for collections
- Use `Union[T1, T2]` for multiple types

#### Docstrings
- Use Google style docstrings
- All public classes, functions, and methods must have docstrings
- Include parameters, returns, and raises sections
- Use `Args:` for parameters, `Returns:` for returns, `Raises:` for exceptions

#### Naming Conventions
- Classes: PascalCase (`GoalService`)
- Functions: snake_case (`create_goal`)
- Variables: snake_case (`user_id`)
- Constants: UPPER_SNAKE_CASE (`MAX_GOALS`)
- Private members: underscore prefix (`_internal_method`)

### Error Handling

#### Exception Hierarchy
```python
class CortexError(Exception):
    """Base exception for Cortex application."""
    pass

class DomainError(CortexError):
    """Exception for domain logic errors."""
    pass

class ValidationError(DomainError):
    """Exception for validation errors."""
    pass

class BusinessRuleError(DomainError):
    """Exception for business rule violations."""
    pass

class InfrastructureError(CortexError):
    """Exception for infrastructure errors."""
    pass

class RepositoryError(InfrastructureError):
    """Exception for repository errors."""
    pass

class ExternalServiceError(InfrastructureError):
    """Exception for external service errors."""
    pass
```

#### Error Handling Best Practices
- Never catch `Exception` broadly
- Catch specific exceptions
- Provide context in error messages
- Use custom exception classes for domain errors
- Log exceptions at appropriate levels
- Ensure resources are cleaned up in finally blocks

### Database Access

#### Repository Pattern
```python
from abc import ABC, abstractmethod
from typing import Optional, List
from cortex.domain.goal_management.models.goal import Goal

class GoalRepository(ABC):
    """Abstract repository for Goal entities."""

    @abstractmethod
    async def save(self, goal: Goal) -> None:
        """Save a goal."""
        pass

    @abstractmethod
    async def find_by_id(self, goal_id: str) -> Optional[Goal]:
        """Find a goal by ID."""
        pass

    @abstractmethod
    async def find_by_user_id(self, user_id: str) -> List[Goal]:
        """Find goals by user ID."""
        pass

    @abstractmethod
    async def delete(self, goal_id: str) -> None:
        """Delete a goal."""
        pass
```

#### Database Operations
- Use async database operations
- Implement transactions in repository layer
- Use connection pooling
- Handle connection errors gracefully
- Parameterize all queries (no SQL injection)
- Use proper indexes for performance

### Event Handling

#### Event Definition
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any

@dataclass
class DomainEvent:
    """Base class for domain events."""
    event_id: str
    event_type: str
    aggregate_id: str
    aggregate_type: str
    occurred_at: datetime
    data: Dict[str, Any]
    metadata: Dict[str, Any]
```

#### Event Handler Pattern
```python
from abc import ABC, abstractmethod

class EventHandler(ABC):
    """Base class for event handlers."""

    @abstractmethod
    async def handle(self, event: DomainEvent) -> None:
        """Handle a domain event."""
        pass

    async def __call__(self, event: DomainEvent) -> None:
        """Make handler callable."""
        try:
            await self.handle(event)
        except Exception as e:
            # Log error and continue
            logger.error(f"Event handler failed: {e}")
            raise
```

#### Event Handler Requirements
- Design handlers to be idempotent
- Validate events before processing
- Handle failures with retry policies
- Log all event processing
- Preserve event order when required

## Testing Strategy

### Test Organization
```
tests/
├── unit/
│   ├── domain/
│   │   ├── goal_management/
│   │   │   ├── test_goal.py
│   │   │   └── test_goal_service.py
│   │   └── habit_formation/
│   ├── application/
│   │   ├── test_create_goal_use_case.py
│   │   └── test_goal_orchestrator.py
│   └── infrastructure/
│       ├── test_goal_repository.py
│       └── test_event_publisher.py
├── integration/
│   ├── api/
│   │   └── test_goal_api.py
│   └── repositories/
│       └── test_goal_repository_integration.py
└── e2e/
    └── scenarios/
        └── test_goal_creation_flow.py
```

### Test Types

#### Unit Tests
- Test individual components in isolation
- Mock all external dependencies
- Fast execution (< 1s per test)
- Cover business logic and edge cases
- Use pytest with fixtures

#### Integration Tests
- Test interaction between components
- Use real database (test instance)
- Test repository implementations
- Test event publishing
- Medium execution time (< 10s per test)

#### End-to-End Tests
- Test complete user flows
- Use real infrastructure
- Test API endpoints
- Test agent orchestration
- Slow execution (< 1m per test)

### Testing Best Practices

#### Pytest Configuration
```ini
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = [
    "--strict-markers",
    "--strict-config",
    "--cov=src",
    "--cov-report=html",
    "--cov-report=term-missing",
]
markers = [
    "unit: Unit tests",
    "integration: Integration tests",
    "e2e: End-to-end tests",
    "slow: Slow running tests",
]
```

#### Fixtures
```python
import pytest
from cortex.domain.goal_management.models.goal import Goal

@pytest.fixture
def sample_goal():
    """Create a sample goal for testing."""
    return Goal(
        goal_id="test-goal-1",
        user_id="user-1",
        title="Test Goal",
        description="A test goal",
        target_date=datetime.now() + timedelta(days=30)
    )

@pytest.fixture
def goal_repository():
    """Create a mock goal repository."""
    return MockGoalRepository()
```

#### Coverage Requirements
- Target: > 80% code coverage
- Critical paths: 100% coverage
- Domain layer: > 90% coverage
- Infrastructure layer: > 70% coverage
- All new features must have tests

## Observability

### Logging

#### Logging Configuration
```python
import logging
import structlog
from cortex.infrastructure.observability.logging import configure_logging

# Configure structured logging
configure_logging(
    level=logging.INFO,
    format="json",
    include_timestamp=True,
    include_caller_info=True
)

logger = structlog.get_logger(__name__)

# Usage
logger.info("Goal created", 
    goal_id=goal.goal_id,
    user_id=goal.user_id,
    title=goal.title
)
```

#### Logging Best Practices
- Use structured logging (JSON format)
- Include correlation IDs in all logs
- Use appropriate log levels (DEBUG, INFO, WARNING, ERROR)
- Log errors with full context and stack traces
- Avoid logging sensitive data (PII, passwords)
- Use contextual loggers for different components

#### Log Levels
- DEBUG: Detailed diagnostic information
- INFO: General informational messages
- WARNING: Warning messages for potential issues
- ERROR: Error messages for failures
- CRITICAL: Critical errors requiring immediate attention

### Metrics

#### Metrics Collection
```python
from prometheus_client import Counter, Histogram, Gauge

# Define metrics
goal_created_counter = Counter(
    'cortex_goals_created_total',
    'Total number of goals created',
    ['user_type', 'goal_category']
)

goal_creation_duration = Histogram(
    'cortex_goal_creation_duration_seconds',
    'Time taken to create goals',
    ['user_type']
)

active_goals_gauge = Gauge(
    'cortex_active_goals',
    'Number of currently active goals'
)

# Usage
def create_goal(user_data: dict) -> Goal:
    with goal_creation_duration.labels(user_type=user_data['type']).time():
        goal = goal_service.create_goal(user_data)
        goal_created_counter.labels(
            user_type=user_data['type'],
            goal_category=goal.category
        ).inc()
        active_goals_gauge.inc()
        return goal
```

#### Metric Categories
- Business metrics: goals created, habits completed, sessions started
- Technical metrics: request duration, error rates, database query time
- System metrics: CPU usage, memory usage, disk I/O
- Agent metrics: agent invocations, agent durations, agent success rates

### Tracing

#### Distributed Tracing
```python
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from cortex.infrastructure.observability.tracing import configure_tracing

# Configure tracing
configure_tracing(
    service_name="cortex-api",
    endpoint="http://localhost:4317"
)

# Instrument FastAPI
FastAPIInstrumentor.instrument_app(app)

# Usage
tracer = trace.get_tracer(__name__)

async def create_goal(goal_data: dict) -> Goal:
    with tracer.start_as_current_span("create_goal") as span:
        span.set_attribute("user_id", goal_data["user_id"])
        span.set_attribute("goal_title", goal_data["title"])
        
        goal = await goal_service.create_goal(goal_data)
        
        span.set_attribute("goal_id", goal.goal_id)
        return goal
```

#### Tracing Best Practices
- Trace all API requests
- Trace database operations
- Trace agent invocations
- Trace external service calls
- Include relevant attributes in spans
- Use child spans for nested operations

## Security Standards

### Authentication
- Use JWT for authentication
- Implement refresh token rotation
- Require MFA for sensitive operations
- Store passwords using bcrypt
- Implement rate limiting for auth endpoints

### Authorization
- Use role-based access control (RBAC)
- Implement attribute-based access control (ABAC)
- Check permissions at application layer
- Implement resource-level permissions
- Audit all authorization decisions

### Data Protection
- Encrypt data at rest
- Encrypt data in transit (TLS 1.3)
- Use key management service
- Identify and protect PII
- Implement data retention policies

### API Security
- Validate all input using schemas
- Implement rate limiting
- Use CORS policies
- Implement CSRF protection
- Sanitize all output

## Performance Standards

### API Performance
- API response time < 500ms (p95)
- API response time < 200ms (p50)
- Page load time < 2s
- Agent response time < 3s
- Database query time < 100ms

### Optimization Strategies
- Use async/await for I/O operations
- Cache expensive computations
- Batch database operations
- Optimize database queries
- Use connection pooling
- Implement CDN for static assets

### Caching Strategy
- Cache frequently accessed data
- Use Redis for distributed caching
- Implement cache invalidation
- Monitor cache hit rates
- Use appropriate cache expiration

## Documentation Standards

### Code Documentation
- All public APIs must have docstrings
- Complex algorithms must have comments
- Use type hints for all functions
- Document configuration options
- Include examples in docstrings

### API Documentation
- Use OpenAPI specification
- Auto-generate from code
- Include example requests/responses
- Document all endpoints
- Include authentication requirements

### Architecture Documentation
- Document architectural decisions (ADRs)
- Create system diagrams
- Document data flows
- Document integration points
- Keep documentation up to date

## CI/CD Standards

### Continuous Integration
- Run tests on every commit
- Run linting and type checking
- Run security scanning
- Build Docker images
- Run integration tests

### Continuous Deployment
- Deploy to staging on merge to main
- Run end-to-end tests before deployment
- Use blue-green deployment
- Implement feature flags
- Monitor deployment metrics

### Quality Gates
- All tests must pass
- Code coverage must meet threshold
- No security vulnerabilities
- No critical bugs
- Performance requirements met