# Domain Modeling Skill

## Overview
This skill defines the methodology for modeling domains using Domain-Driven Design (DDD) principles for the Cortex project, ensuring clear bounded contexts, proper aggregate design, and effective event modeling.

## Objectives

1. Create well-defined bounded contexts with clear responsibilities
2. Design proper aggregates that maintain invariants
3. Identify value objects for immutable concepts
4. Define domain events for important business facts
5. Create clear use cases for domain operations
6. Ensure all domain logic is isolated from infrastructure

## Responsibilities

### Primary Responsibilities
- Identify and define bounded contexts
- Design aggregates with proper invariants
- Create value objects for domain concepts
- Define domain events for business facts
- Specify use cases for domain operations
- Document all domain decisions

### Secondary Responsibilities
- Ensure domain boundaries are respected
- Validate domain model consistency
- Identify potential domain model evolutions
- Maintain ubiquitous language consistency

## Expected Inputs

### Input Sources
1. **Product Documentation**
   - Product vision and goals
   - User personas and needs
   - Feature specifications
   - User journeys and flows

2. **Business Rules**
   - Business requirements
   - Business constraints
   - Business policies
   - Business processes

3. **Technical Constraints**
   - Architecture patterns
   - Technology limitations
   - Performance requirements
   - Integration requirements

### Input Validation
- Requirements must be clear and specific
- Business rules must be consistent
- Technical constraints must be realistic
- Product documentation must be complete

## Expected Outputs

### Required Artifacts for Each Domain
1. **Domain Context Document**
   - Domain name and purpose
   - Domain responsibilities
   - Domain boundaries
   - Domain relationships

2. **Entity Definitions**
   - Entity names and purposes
   - Entity attributes and types
   - Entity relationships
   - Entity lifecycle

3. **Value Object Definitions**
   - Value object names and purposes
   - Value object attributes
   - Value object immutability
   - Value object equality

4. **Aggregate Definitions**
   - Aggregate roots
   - Aggregate boundaries
   - Aggregate invariants
   - Aggregate lifecycle

5. **Domain Event Definitions**
   - Event names and purposes
   - Event payloads
   - Event triggers
   - Event handlers

6. **Use Case Definitions**
   - Use case names and purposes
   - Use case scenarios
   - Use case preconditions
   - Use case postconditions

7. **Invariant Definitions**
   - Business rules
   - Validation rules
   - Consistency rules
   - Integrity rules

## Domain Modeling Process

### Step 1: Domain Identification

#### Domain Discovery
1. Analyze product features and capabilities
2. Identify core business concepts
3. Map business processes to domains
4. Define domain boundaries based on business capabilities

#### Domain Characteristics
- Each domain has a single, clear purpose
- Each domain has its own ubiquitous language
- Each domain can evolve independently
- Each domain has minimal coupling with other domains

#### Domain Naming
- Use business terminology
- Use singular nouns
- Use descriptive names
- Avoid technical terms

#### Output: Domain Context Document
```markdown
# [Domain Name]

## Purpose
- Primary purpose of the domain
- Business value provided
- Problems solved

## Responsibilities
- Core responsibilities
- Business rules enforced
- Capabilities provided

## Boundaries
- What is inside the domain
- What is outside the domain
- Integration points
- Communication patterns

## Relationships
- Upstream dependencies
- Downstream consumers
- Collaborative relationships
- Published events

## Ubiquitous Language
- Domain-specific terminology
- Business definitions
- Common patterns
- Communication style
```

#### Quality Criteria
- [ ] Purpose is clear and specific
- [ ] Responsibilities are well-defined
- [ ] Boundaries are explicit
- [ ] Relationships are documented
- [ ] Language is consistent with business

### Step 2: Entity Identification

#### Entity Characteristics
- Has a unique identity
- Has a lifecycle
- Has state that changes over time
- Is distinguishable from other entities

#### Entity Discovery
1. Identify nouns in business requirements
2. Determine which nouns have identity
3. Identify which nouns have changing state
4. Identify which nouns have lifecycles

#### Entity Definition Template
```python
class [EntityName]:
    """
    [Entity purpose]
    
    [Business rules]
    """
    
    def __init__(
        self,
        entity_id: EntityId,
        [attributes]: [types]
    ):
        self._entity_id = entity_id
        self._[attribute]: [type] = [attribute]
        # ... other attributes
        
        self._validate_initial_state()
    
    @property
    def entity_id(self) -> EntityId:
        """Unique identifier for the entity."""
        return self._entity_id
    
    # Business methods
    def [business_method](self, [parameters]) -> None:
        """
        [Method purpose]
        
        [Business rules]
        [Side effects]
        """
        [validation]
        [state_changes]
        [domain_events]
    
    def _validate_initial_state(self) -> None:
        """Validate initial state of entity."""
        [validation_logic]
    
    def _validate_business_rules(self) -> None:
        """Validate business rules."""
        [business_rule_validation]
    
    def _add_domain_event(self, event: DomainEvent) -> None:
        """Add domain event to entity."""
        [event_addition_logic]
    
    def __eq__(self, other: object) -> bool:
        """Entity equality based on identity."""
        if not isinstance(other, [EntityName]):
            return False
        return self._entity_id == other._entity_id
    
    def __hash__(self) -> int:
        """Hash based on entity identity."""
        return hash(self._entity_id)
```

#### Entity Best Practices
- Encapsulate state (private attributes)
- Expose behavior through methods
- Maintain invariants
- Emit domain events
- Validate state changes

#### Quality Criteria
- [ ] Entity has clear identity
- [ ] Entity has defined lifecycle
- [ ] State is properly encapsulated
- [ ] Business methods are clear
- [ ] Invariants are maintained
- [ ] Domain events are emitted

### Step 3: Value Object Identification

#### Value Object Characteristics
- Has no identity
- Is immutable
- Is defined by its attributes
- Can be shared freely

#### Value Object Discovery
1. Identify concepts that describe things
2. Identify concepts that don't need identity
3. Identify concepts that are used in multiple contexts
4. Identify concepts that should be immutable

#### Value Object Definition Template
```python
from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class [ValueObjectName]:
    """
    [Value object purpose]
    
    [Business rules]
    """
    
    [attribute]: [type]
    [attribute]: [type]
    
    def __post_init__(self) -> None:
        """Validate value object after initialization."""
        self._validate()
    
    def _validate(self) -> None:
        """Validate value object."""
        [validation_logic]
    
    @classmethod
    def create(cls, [parameters]) -> '[ValueObjectName]':
        """
        Factory method for creating value object.
        
        [Validation rules]
        [Error handling]
        """
        [validation]
        return cls([parameters])
    
    def __eq__(self, other: object) -> bool:
        """Value object equality based on attributes."""
        if not isinstance(other, [ValueObjectName]):
            return False
        return [attribute_comparisons]
    
    def __hash__(self) -> int:
        """Hash based on value object attributes."""
        return hash(([attributes]))
```

#### Value Object Best Practices
- Make immutable (frozen=True)
- Validate on creation
- Override __eq__ and __hash__
- Provide factory methods for complex creation
- Keep small and focused

#### Quality Criteria
- [ ] Value object is immutable
- [ ] Value object has no identity
- [ ] Value object is validated on creation
- [ ] Equality is attribute-based
- [ ] Value object is small and focused

### Step 4: Aggregate Identification

#### Aggregate Characteristics
- Has a single aggregate root
- Maintains business invariants
- Controls access to internal entities
- Is a consistency boundary
- Is a transaction boundary

#### Aggregate Discovery
1. Identify groups of entities that work together
2. Identify business invariants that must be maintained
3. Identify transaction boundaries
4. Identify consistency boundaries

#### Aggregate Definition Template
```python
class [AggregateRoot]:
    """
    [Aggregate purpose]
    
    [Invariants maintained]
    """
    
    def __init__(
        self,
        aggregate_id: AggregateId,
        [attributes]: [types]
    ):
        self._aggregate_id = aggregate_id
        self._[entity]: [EntityType] = [entity]
        self._[value_object]: [ValueObjectType] = [value_object]
        # ... other entities and value objects
        
        self._domain_events: List[DomainEvent] = []
        self._validate_initial_state()
    
    @property
    def aggregate_id(self) -> AggregateId:
        """Unique identifier for the aggregate."""
        return self._aggregate_id
    
    # Business methods that maintain invariants
    def [business_method](self, [parameters]) -> None:
        """
        [Method purpose]
        
        [Invariants]
        [Side effects]
        """
        self._validate_preconditions()
        [business_logic]
        self._maintain_invariants()
        self._add_domain_event([event])
    
    def _validate_preconditions(self) -> None:
        """Validate preconditions before business operation."""
        [precondition_validation]
    
    def _maintain_invariants(self) -> None:
        """Maintain business invariants."""
        [invariant_maintenance]
    
    def _add_domain_event(self, event: DomainEvent) -> None:
        """Add domain event to aggregate."""
        self._domain_events.append(event)
    
    def get_domain_events(self) -> List[DomainEvent]:
        """Get all domain events from aggregate."""
        return self._domain_events.copy()
    
    def clear_domain_events(self) -> None:
        """Clear domain events from aggregate."""
        self._domain_events.clear()
    
    def _validate_initial_state(self) -> None:
        """Validate initial state of aggregate."""
        [initial_state_validation]
    
    def __eq__(self, other: object) -> bool:
        """Aggregate equality based on aggregate root identity."""
        if not isinstance(other, [AggregateRoot]):
            return False
        return self._aggregate_id == other._aggregate_id
    
    def __hash__(self) -> int:
        """Hash based on aggregate identity."""
        return hash(self._aggregate_id)
```

#### Aggregate Best Practices
- Keep aggregates small
- Use aggregate root for all access
- Maintain invariants within aggregate
- Use optimistic concurrency
- Emit domain events from aggregate root

#### Quality Criteria
- [ ] Aggregate has clear root
- [ ] Aggregate maintains invariants
- [ ] Aggregate is transaction boundary
- [ ] Aggregate is consistency boundary
- [ ] Aggregate emits domain events
- [ ] Aggregate is appropriately sized

### Step 5: Domain Event Identification

#### Domain Event Characteristics
- Represents a business fact
- Is immutable
- Has a clear business meaning
- Is published by aggregates
- Is consumed by event handlers

#### Domain Event Discovery
1. Identify important business facts
2. Identify state changes that matter
3. Identify cross-domain communication needs
4. Identify audit requirements

#### Domain Event Definition Template
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any

@dataclass(frozen=True)
class [EventName]:
    """
    [Event purpose]
    
    [Business meaning]
    [Published by]
    [Consumed by]
    """
    
    event_id: str
    aggregate_id: str
    aggregate_type: str
    occurred_at: datetime
    data: Dict[str, Any]
    metadata: Dict[str, Any]
    
    @classmethod
    def create(
        cls,
        aggregate_id: str,
        aggregate_type: str,
        [event_specific_data]: [types]
    ) -> '[EventName]':
        """
        Create domain event.
        
        [Event creation rules]
        """
        event_id = generate_event_id()
        occurred_at = datetime.utcnow()
        
        data = {
            [event_specific_data]
        }
        
        metadata = {
            "event_type": cls.__name__,
            "source": "cortex",
            "version": "1.0"
        }
        
        return cls(
            event_id=event_id,
            aggregate_id=aggregate_id,
            aggregate_type=aggregate_type,
            occurred_at=occurred_at,
            data=data,
            metadata=metadata
        )
```

#### Domain Event Best Practices
- Make events immutable
- Include all relevant data
- Use clear, descriptive names
- Version event schemas
- Handle idempotency in consumers

#### Quality Criteria
- [ ] Event represents business fact
- [ ] Event is immutable
- [ ] Event has clear meaning
- [ ] Event contains necessary data
- [ ] Event is properly versioned

### Step 6: Use Case Identification

#### Use Case Characteristics
- Represents a user goal
- Describes a complete interaction
- Has clear preconditions
- Has clear postconditions
- Provides business value

#### Use Case Discovery
1. Identify user goals and scenarios
2. Identify system capabilities
3. Identify business processes
4. Identify integration points

#### Use Case Definition Template
```markdown
# [Use Case Name]

## Overview
- Use case purpose
- User goal
- Business value

## Actors
- Primary actor
- Secondary actors
- Their roles and responsibilities

## Preconditions
- System state requirements
- User requirements
- Data requirements
- Resource requirements

## Main Flow
1. [Step description]
   - [Validation required]
   - [Business logic]
   - [State changes]
   - [Events emitted]

## Alternative Flows
1. [Alternative scenario]
   - [Trigger condition]
   - [Steps to handle]
   - [Expected outcome]

## Postconditions
- System state changes
- Data changes
- Events published
- User notifications

## Error Handling
- [Error condition]
  - [Error detection]
  - [Error handling]
  - [User feedback]

## Business Rules
- [Business rule 1]
- [Business rule 2]

## Integration Points
- [External service calls]
- [Domain events published]
- [External events consumed]

## Performance Requirements
- [Response time requirements]
- [Throughput requirements]
- [Resource requirements]
```

#### Use Case Best Practices
- Focus on user goals
- Include error handling
- Define clear preconditions
- Define clear postconditions
- Identify business rules

#### Quality Criteria
- [ ] Use case has clear purpose
- [ ] Actors are identified
- [ ] Preconditions are defined
- [ ] Main flow is complete
- [ ] Alternative flows are covered
- [ ] Postconditions are defined
- [ ] Error handling is specified

### Step 7: Invariant Definition

#### Invariant Characteristics
- Represents business rules
- Must always be true
- Is maintained within aggregate
- Is validated before state changes

#### Invariant Discovery
1. Identify business rules
2. Identify consistency requirements
3. Identify integrity constraints
4. Identify validation requirements

#### Invariant Definition Template
```python
class [AggregateName]Invariants:
    """
    Business invariants for [AggregateName].
    
    [Invariant descriptions]
    """
    
    @staticmethod
    def validate_[invariant_name](
        [parameters]: [types]
    ) -> None:
        """
        Validate [invariant description].
        
        [Business rule]
        [Exception raised]
        """
        if [invariant_violation]:
            raise [InvariantViolationException](
                [error_message]
            )
    
    @staticmethod
    def validate_all_invariants(
        aggregate: [AggregateType]
    ) -> None:
        """
        Validate all invariants for aggregate.
        
        [All invariants checked]
        """
        [InvariantName].validate_[invariant_name](
            [parameters]
        )
        # ... other invariants
```

#### Invariant Best Practices
- Make invariants explicit
- Validate before state changes
- Provide clear error messages
- Document business rules
- Keep invariants focused

#### Quality Criteria
- [ ] Invariant represents business rule
- [ ] Invariant is always true
- [ ] Invariant is validated
- [ ] Invariant has clear error handling
- [ ] Invariant is documented

## Mandatory Checklist

### Before Starting Domain Modeling
- [ ] Product documentation reviewed
- [ ] Business rules identified
- [ ] Technical constraints understood
- [ ] Domain boundaries初步 identified

### During Domain Modeling
- [ ] Domain contexts identified and documented
- [ ] Entities identified and defined
- [ ] Value objects identified and defined
- [ ] Aggregates identified and designed
- [ ] Domain events identified and defined
- [ ] Use cases identified and documented
- [ ] Invariants identified and enforced

### Before Completing Domain Modeling
- [ ] All domain contexts have clear boundaries
- [ ] All entities have clear identity and lifecycle
- [ ] All value objects are immutable
- [ ] All aggregates maintain invariants
- [ ] All domain events represent business facts
- [ ] All use cases have clear flows
- [ ] All invariants are validated
- [ ] Ubiquitous language is consistent
- [ ] Domain model is documented

## Anti-Patterns to Avoid

### Anemic Domain Model
- **Problem**: Entities with no behavior, only data
- **Prevention**: Ensure entities have business methods that encapsulate logic

### God Aggregate
- **Problem**: Aggregates that are too large and complex
- **Prevention**: Keep aggregates small, focused on single responsibility

### Leakage of Invariants
- **Problem**: Invariants not maintained within aggregate boundaries
- **Prevention**: Always validate invariants within aggregate before state changes

### Improper Value Objects
- **Problem**: Value objects with identity or mutable state
- **Prevention**: Ensure value objects are immutable and have no identity

### Missing Domain Events
- **Problem**: Important business facts not captured as events
- **Prevention**: Identify all important business facts and create corresponding events

### Over-Engineering
- **Problem**: Creating too many bounded contexts or entities
- **Prevention**: Start simple, evolve domain model based on actual needs

### Ignored Ubiquitous Language
- **Problem**: Using technical terms instead of business language
- **Prevention**: Always use business terminology in domain model

### Direct Database Access
- **Problem**: Domain layer accessing database directly
- **Prevention**: Domain layer should have no infrastructure dependencies

## Validation Criteria

### Automated Validation
- All entities have unique identifiers
- All value objects are immutable
- All aggregates have single root
- All domain events are immutable
- All invariants are validated

### Manual Validation
- Domain boundaries match business capabilities
- Entities represent business concepts with identity
- Value objects represent business concepts without identity
- Aggregates maintain business invariants
- Domain events represent important business facts
- Use cases represent user goals
- Invariants represent business rules

## Domain Model Quality Metrics

### Complexity Metrics
- Number of bounded contexts (should be minimal initially)
- Average aggregate size (should be < 5 entities)
- Average entity methods (should be < 10)
- Average use case steps (should be < 10)

### Coupling Metrics
- Domain-to-domain coupling (should be minimal)
- Aggregate-to-aggregate coupling (should be through events only)
- Entity-to-entity coupling (should be within aggregates only)

### Completeness Metrics
- Percentage of business concepts modeled (target: 100%)
- Percentage of business rules enforced (target: 100%)
- Percentage of use cases documented (target: 100%)