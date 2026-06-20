# Architecture Vision

## Overview
Cortex follows Domain-Driven Design (DDD), Clean Architecture, and Agent-Oriented Design principles to create a maintainable, testable, and evolvable system that can scale from a modular monolith to distributed services.

## Core Architectural Principles

### 1. Domain-Driven Design
The system is organized around business domains, not technical layers:
- **Bounded Contexts**: Each domain has explicit boundaries and is independent
- **Ubiquitous Language**: Domain concepts are reflected in code names
- **Domain Logic**: Business rules live in the domain layer
- **Aggregates**: Business invariants are enforced within aggregates
- **Domain Events**: Important domain facts are captured as events

### 2. Clean Architecture
Dependencies are controlled and point inward:
- **Domain Layer**: Contains only domain logic and no external dependencies
- **Application Layer**: Orchestrates domain logic and use cases
- **Infrastructure Layer**: Implements technical details (DB, APIs, etc.)
- **Presentation Layer**: Handles user interaction
- **Dependencies**: Always point from outer to inner layers

### 3. Modular Monolith
Start as a monolith with modular boundaries:
- **Modules**: Feature-based modules with clear boundaries
- **Independence**: Modules can be developed and tested independently
- **Communication**: Inter-module communication is explicit
- **Evolution**: Modules can be extracted as services when needed
- **Simplicity**: Avoids distributed system complexity initially

### 4. Event-Driven Architecture
Components communicate through events:
- **Domain Events**: Capture business facts within bounded contexts
- **Event Bus**: Distributes events to subscribers
- **Event Handlers**: React to events asynchronously
- **Idempotency**: All event handlers must be idempotent
- **Ordering**: Event ordering is guaranteed when required

### 5. Agent-Oriented Design
AI agents are first-class architectural components:
- **Explicit Responsibilities**: Each agent has a clear, single responsibility
- **Context Injection**: Agents receive explicit context for each operation
- **Memory Management**: Agents maintain appropriate memory of interactions
- **Orchestrated Communication**: Agents never communicate directly
- **Observability**: All agent actions are logged and traced

## System Architecture

### Layer Structure

```
┌─────────────────────────────────────────┐
│         Presentation Layer              │
│  (API Gateway, GraphQL, UI Controllers) │
└─────────────────────────────────────────┘
                    ▲
                    │
┌─────────────────────────────────────────┐
│        Application Layer                │
│  (Use Cases, Orchestration, Workflows)  │
└─────────────────────────────────────────┘
                    ▲
                    │
┌─────────────────────────────────────────┐
│           Domain Layer                  │
│  (Entities, Value Objects, Domain Logic)│
└─────────────────────────────────────────┘
                    ▲
                    │
┌─────────────────────────────────────────┐
│      Infrastructure Layer               │
│  (Database, External APIs, Messaging)   │
└─────────────────────────────────────────┘
```

### Bounded Contexts

#### Goal Management Context
- Goal creation and management
- Goal progress tracking
- Goal achievement criteria
- Domain events: GoalCreated, GoalProgressUpdated, GoalAchieved

#### Habit Formation Context
- Habit definition and design
- Habit tracking and consistency
- Habit reinforcement strategies
- Domain events: HabitCreated, HabitCompleted, HabitStreakUpdated

#### User Profile Context
- User profile management
- Preferences and settings
- Personal insights and patterns
- Domain events: UserRegistered, ProfileUpdated, PreferencesChanged

#### Coaching Context
- Conversational coaching sessions
- Guided reflections and check-ins
- Personalized recommendations
- Domain events: CoachingSessionStarted, CoachingMessageSent, RecommendationProvided

#### Agent Context
- Agent orchestration and management
- Agent memory and context
- Agent tool access
- Domain events: AgentInvoked, AgentCompleted, AgentContextUpdated

#### Analytics Context
- Progress tracking and metrics
- Pattern recognition and insights
- Predictive recommendations
- Domain events: MetricsUpdated, InsightsGenerated, RecommendationsUpdated

#### Integration Context
- Third-party integrations
- Data synchronization
- External service coordination
- Domain events: IntegrationAdded, DataSynced, ExternalEventReceived

### Module Structure

```
src/
├── goal_management/
│   ├── domain/
│   │   ├── models/
│   │   ├── repositories/
│   │   └── events/
│   ├── application/
│   │   ├── services/
│   │   └── use_cases/
│   └── infrastructure/
│       ├── persistence/
│       ├── api/
│       └── messaging/
│
├── habit_formation/
│   ├── domain/
│   ├── application/
│   └── infrastructure/
│
├── user_profile/
│   ├── domain/
│   ├── application/
│   └── infrastructure/
│
├── coaching/
│   ├── domain/
│   ├── application/
│   └── infrastructure/
│
├── agents/
│   ├── domain/
│   ├── application/
│   └── infrastructure/
│
├── analytics/
│   ├── domain/
│   ├── application/
│   └── infrastructure/
│
└── integration/
    ├── domain/
    ├── application/
    └── infrastructure/
```

## Agent Architecture

### Agent Design Principles

1. **Single Responsibility**: Each agent has one clear purpose
2. **Context Awareness**: Agents understand the full context of their operations
3. **Memory Management**: Agents remember relevant past interactions
4. **Explicit Communication**: All communication goes through orchestrators
5. **Observability**: Every agent action is logged and traceable

### Agent Types

#### Goal Advisor Agent
- Responsibility: Help users define and refine goals
- Context: User profile, goal history, behavioral patterns
- Memory: User's past goals and outcomes
- Tools: Goal creation, goal analysis, pattern matching

#### Habit Designer Agent
- Responsibility: Design effective habit formation strategies
- Context: User preferences, schedule, past habit attempts
- Memory: User's habit history and success rates
- Tools: Habit modeling, behavior analysis, nudge generation

#### Flow Coach Agent
- Responsibility: Optimize flow states and productivity
- Context: Work patterns, energy levels, focus metrics
- Memory: User's flow triggers and optimal conditions
- Tools: Flow analysis, schedule optimization, distraction management

#### Conversational Coach Agent
- Responsibility: Provide personalized coaching through conversation
- Context: Current situation, conversation history, user goals
- Memory: Conversation history and coaching outcomes
- Tools: Natural language processing, context management, recommendation

#### Insight Generator Agent
- Responsibility: Generate insights from user data
- Context: All user data, patterns, correlations
- Memory: Historical insights and their accuracy
- Tools: Data analysis, pattern recognition, machine learning

#### Integration Agent
- Responsibility: Coordinate external integrations
- Context: Available integrations, user preferences, data needs
- Memory: Integration status and history
- Tools: API clients, data synchronization, error handling

### Agent Orchestration

```
┌─────────────────────────────────────┐
│      Agent Orchestrator             │
│  (Agno-based orchestration)         │
└─────────────────────────────────────┘
              │
              ├─── Goal Advisor Agent
              ├─── Habit Designer Agent
              ├─── Flow Coach Agent
              ├─── Conversational Coach Agent
              ├─── Insight Generator Agent
              └── Integration Agent
```

### Agent Communication Rules

1. **No Direct Communication**: Agents never call other agents directly
2. **Orchestrator Mediation**: All communication goes through the orchestrator
3. **Context Propagation**: Context is explicitly passed through orchestration
4. **Event-Based**: Agents communicate through domain events when needed
5. **Memory Isolation**: Each agent maintains its own memory

## Data Architecture

### Database Strategy

#### PostgreSQL (Primary Database)
- User data and profiles
- Goals and habits
- Analytics and metrics
- Transactional data
- Use pgvector for embeddings

#### Redis (Cache and Session Store)
- Session management
- Caching frequently accessed data
- Real-time analytics counters
- Rate limiting

#### Event Store (Append-Only Log)
- Domain events
- Event sourcing for critical aggregates
- Audit trail
- Replay capability

### Data Access Patterns

1. **Repository Pattern**: All database access through repositories
2. **Unit of Work**: Transaction management in application layer
3. **Read Models**: Separate read models for queries
4. **CQRS**: Separate command and query responsibilities
5. **No Direct Access**: Never access database from domain or agent layers

### Vector Storage

#### pgvector Integration
- Store embeddings for semantic search
- Enable agent context retrieval
- Support similarity matching
- Maintain vector indexes

#### Embedding Strategy
- Generate embeddings for:
  - User conversations
  - Goals and descriptions
  - Habit patterns
  - Coaching interactions

## Event Architecture

### Event Types

#### Domain Events
- Business facts that occurred
- Published by domain layer
- Processed by event handlers

#### Integration Events
- External system events
- Published by integration layer
- Mapped to domain events

#### System Events
- Infrastructure events
- Published by infrastructure layer
- Used for monitoring and alerts

### Event Processing

#### Event Bus
- Central event distribution
- Topic-based routing
- Reliable delivery
- Ordered processing when required

#### Event Handlers
- Process events asynchronously
- Must be idempotent
- Handle failures gracefully
- Provide observability

### Event Store

#### Append-Only Log
- All events stored permanently
- Supports event replay
- Provides audit trail
- Enables temporal queries

## Security Architecture

### Authentication & Authorization

#### Authentication
- JWT-based authentication
- Refresh token rotation
- Multi-factor authentication for sensitive operations
- Session management

#### Authorization
- Role-based access control (RBAC)
- Attribute-based access control (ABAC)
- Permission checks at application layer
- Resource-level permissions

### Data Protection

#### Encryption
- Data encrypted at rest
- Data encrypted in transit
- Key management service integration
- Secure key rotation

#### Privacy
- PII identification and protection
- Data minimization
- Right to be forgotten
- GDPR compliance

### API Security

#### Rate Limiting
- Per-user rate limits
- Per-endpoint rate limits
- Distributed rate limiting
- Rate limit headers

#### Input Validation
- Schema validation for all inputs
- SQL injection prevention
- XSS prevention
- CSRF protection

## Scalability Strategy

### Horizontal Scaling
- Stateless application services
- Load balancer distribution
- Database read replicas
- Connection pooling

### Vertical Scaling
- Optimize queries
- Implement caching
- Use materialized views
- Database indexing

### Gradual Microservice Migration
- Extract modules as needed
- Maintain module boundaries
- Use API gateways for routing
- Implement service discovery

## Observability Strategy

### Logging
- Structured JSON logging
- Correlation IDs across requests
- Log levels (DEBUG, INFO, WARNING, ERROR)
- Log aggregation and search

### Metrics
- Business metrics (goals created, habits completed)
- Technical metrics (response times, error rates)
- System metrics (CPU, memory, disk)
- Custom metrics for domain events

### Tracing
- Distributed tracing across services
- Request correlation
- Agent execution tracing
- Database query tracing

### Monitoring
- Real-time dashboards
- Alerting on thresholds
- Health checks
- Performance monitoring

## Technology Stack

### Backend
- **Python**: Primary language
- **FastAPI**: Web framework
- **Agno**: Agent orchestration
- **PostgreSQL**: Primary database
- **Redis**: Cache and sessions
- **pgvector**: Vector similarity search

### Frontend
- **Next.js**: React framework
- **TypeScript**: Type safety
- **Tailwind CSS**: Styling
- **React Query**: Data fetching

### AI/ML
- **Gemini**: Language model
- **OpenAI embeddings**: Vector embeddings
- **Custom models**: Specialized predictions

### Infrastructure
- **Docker**: Containerization
- **Kubernetes**: Orchestration (future)
- **GitHub Actions**: CI/CD
- **AWS**: Cloud provider

## Quality Attributes

### Performance
- API response time < 500ms (p95)
- Page load time < 2s
- Agent response time < 3s
- Database query time < 100ms

### Availability
- 99.9% uptime
- Graceful degradation
- No single point of failure
- Health check endpoints

### Maintainability
- > 80% test coverage
- Clear code organization
- Comprehensive documentation
- Low coupling, high cohesion

### Scalability
- Support 1M concurrent users
- Handle 10K requests per second
- Horizontal scaling capability
- Database read replicas

### Security
- Zero known vulnerabilities
- Regular security audits
- Security testing in CI/CD
- Incident response plan

## Evolution Path

### Phase 1: Modular Monolith
- Single deployment
- Module boundaries
- Shared database
- Event bus in-memory

### Phase 2: Distributed Monolith
- Multiple services
- Separate databases per context
- External event bus
- API gateway

### Phase 3: Microservices
- Independent deployments
- Service-specific databases
- Event-driven communication
- Circuit breakers

### Phase 4: Serverless (Future)
- Function-based services
- Managed databases
- Auto-scaling
- Pay-per-use