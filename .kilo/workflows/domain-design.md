# Domain Design Workflow

## Overview
Workflow for designing domains using Domain-Driven Design (DDD), ensuring clear bounded contexts, proper aggregates, and effective event modeling.

## Flow

```
Knowledge Base
    ↓
Domains
    ↓
Entities
    ↓
Events
    ↓
Casos de Uso
    ↓
Revisão
```

## Inputs

### Entry Requirements
- Product documentation from product discovery
- Business requirements
- User stories and use cases
- Technical constraints
- Architecture patterns

### Prerequisites
- Access to domain modeling skill
- Access to product documentation
- Access to business requirements
- Understanding of DDD principles
- Understanding of Cortex architecture

## Outputs

### Required Deliverables
1. **Bounded Contexts**
   - Context definitions
   - Context boundaries
   - Context relationships
   - Ubiquitous language

2. **Domain Models**
   - Entity definitions
   - Value object definitions
   - Aggregate definitions
   - Invariant definitions

3. **Domain Events**
   - Event definitions
   - Event schemas
   - Event handlers
   - Event flows

4. **Use Cases**
   - Use case definitions
   - Use case scenarios
   - Use case flows
   - Use case acceptance criteria

## Process Steps

### Step 1: Knowledge Base Review

#### Actions
1. Review product vision
2. Review user personas
3. Review behavioral frameworks
4. Review feature specifications
5. Review user journeys

#### Review Checklist
```markdown
## Knowledge Base Review Checklist

### Product Understanding
- [ ] Product vision understood
- [ ] Product goals understood
- [ ] Target users understood
- [ ] Value proposition understood

### Feature Understanding
- [ ] Feature specifications reviewed
- [ ] User journeys reviewed
- [ ] User stories reviewed
- [ ] Use cases reviewed

### Behavioral Frameworks
- [ ] Flow Theory framework reviewed
- [ ] WOOP framework reviewed
- [ ] Behavioral Design framework reviewed
- [ ] Coaching framework reviewed
- [ ] Gamification framework reviewed

### Constraints
- [ ] Technical constraints understood
- [ ] Business constraints understood
- [ ] Ethical constraints understood
```

### Step 2: Domain Identification

#### Actions
1. Identify core business concepts
2. Identify business capabilities
3. Define bounded contexts
4. Define context boundaries
5. Define ubiquitous language

#### Domain Identification Template
```markdown
# Bounded Context: [Context Name]

## Purpose
- [What is the primary purpose of this context?]
- [What business value does it provide?]
- [What problems does it solve?]

## Core Concepts
- [Concept 1]: [description]
- [Concept 2]: [description]
- [Concept 3]: [description]

## Responsibilities
- [Responsibility 1]: [description]
- [Responsibility 2]: [description]
- [Responsibility 3]: [description]

## Boundaries
### Inside the Context
- [What is inside this context?]

### Outside the Context
- [What is outside this context?]

### Integration Points
- [Integration 1]: [description]
- [Integration 2]: [description]

## Relationships
### Upstream Dependencies
- [Dependency 1]: [context, purpose]

### Downstream Consumers
- [Consumer 1]: [context, purpose]

### Collaborative Relationships
- [Collaboration 1]: [contexts involved, purpose]

## Ubiquitous Language
### Terminology
- [Term 1]: [definition]
- [Term 2]: [definition]
- [Term 3]: [definition]

### Communication Patterns
- [Pattern 1]: [description]
- [Pattern 2]: [description]
```

#### Quality Criteria
- [ ] Context has clear purpose
- [ ] Context has well-defined boundaries
- [ ] Context has minimal coupling
- [ ] Context has clear responsibilities
- [ ] Context has consistent language

### Step 3: Entity Design

#### Actions
1. Identify entities in each context
2. Define entity attributes
3. Define entity behavior
4. Define entity lifecycle
5. Define entity relationships

#### Entity Design Template
```python
class [EntityName]:
    """
    [Entity purpose]
    
    [Business rules]
    [Invariants]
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
    
    def __eq__(self, other: object) -> bool:
        """Entity equality based on identity."""
        if not isinstance(other, [EntityName]):
            return False
        return self._entity_id == other._entity_id
    
    def __hash__(self) -> int:
        """Hash based on entity identity."""
        return hash(self._entity_id)
```

#### Quality Criteria
- [ ] Entity has clear identity
- [ ] Entity has defined lifecycle
- [ ] State is properly encapsulated
- [ ] Business methods are clear
- [ ] Invariants are maintained

### Step 4: Value Object Design

#### Actions
1. Identify value objects
2. Define value object attributes
3. Define value object immutability
4. Define value object equality
5. Define value object validation

#### Value Object Design Template
```python
from dataclasses import dataclass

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
```

#### Quality Criteria
- [ ] Value object is immutable
- [ ] Value object has no identity
- [ ] Value object is validated on creation
- [ ] Equality is attribute-based
- [ ] Value object is small and focused

### Step 5: Aggregate Design

#### Actions
1. Identify aggregates
2. Define aggregate roots
3. Define aggregate boundaries
4. Define aggregate invariants
5. Define aggregate lifecycle

#### Aggregate Design Template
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
```

#### Quality Criteria
- [ ] Aggregate has clear root
- [ ] Aggregate maintains invariants
- [ ] Aggregate is transaction boundary
- [ ] Aggregate is consistency boundary
- [ ] Aggregate is appropriately sized

### Step 6: Event Design

#### Actions
1. Identify domain events
2. Define event schemas
3. Define event triggers
4. Define event handlers
5. Define event flows

#### Event Design Template
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any

@dataclass(frozen=True)
class [EventName]:
    """
    [Event purpose]
    
    [Business meaning]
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
        """Create domain event."""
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

#### Quality Criteria
- [ ] Event represents business fact
- [ ] Event is immutable
- [ ] Event has clear meaning
- [ ] Event contains necessary data
- [ ] Event is properly versioned

### Step 7: Use Case Design

#### Actions
1. Identify use cases
2. Define use case scenarios
3. Define use case flows
4. Define use case acceptance criteria
5. Define use case error handling

#### Use Case Design Template
```markdown
# [Use Case Name]

## Overview
- **Purpose**: [use case purpose]
- **User Goal**: [user goal]
- **Business Value**: [business value]

## Actors
- **Primary Actor**: [who initiates]
- **Secondary Actors**: [other participants]

## Preconditions
- [Precondition 1]
- [Precondition 2]

## Main Flow
1. [User action]
   - [System validation]
   - [Business logic]
   - [State changes]
   - [Events emitted]

2. [User action]
   - [System validation]
   - [Business logic]
   - [State changes]
   - [Events emitted]

## Alternative Flows
1. **[Alternative Scenario]**
   - **Trigger**: [what triggers this]
   - **Steps**: [how to handle]
   - **Outcome**: [expected result]

## Postconditions
- [Postcondition 1]
- [Postcondition 2]

## Error Handling
- **[Error Condition]**: [how to handle]

## Business Rules
- [Business rule 1]
- [Business rule 2]

## Events Produced
- [Event 1]: [when and why]
- [Event 2]: [when and why]
```

#### Quality Criteria
- [ ] Use case has clear purpose
- [ ] Actors are identified
- [ ] Preconditions are defined
- [ ] Main flow is complete
- [ ] Alternative flows are covered
- [ ] Postconditions are defined

### Step 8: Review

#### Actions
1. Review with architects
2. Review with developers
3. Review with product owners
4. Address feedback
5. Get approval

#### Review Checklist
```markdown
## Domain Design Review Checklist

### Completeness
- [ ] All bounded contexts defined
- [ ] All entities identified
- [ ] All value objects identified
- [ ] All aggregates defined
- [ ] All events defined
- [ ] All use cases defined

### Quality
- [ ] Contexts have clear boundaries
- [ ] Entities have clear identity
- [ ] Value objects are immutable
- [ ] Aggregates maintain invariants
- [ ] Events represent business facts
- [ ] Use cases are complete

### Architecture
- [ ] Follows DDD principles
- [ ] Follows Clean Architecture
- [ ] Follows Event-Driven Architecture
- [ ] Follows Cortex architecture
- [ ] No architectural violations

### Implementation
- [ ] Design is implementable
- [ ] Design is testable
- [ ] Design is maintainable
- [ ] Design is scalable
- [ ] Design is performant

### Approval
- [ ] Architect approval
- [ ] Developer approval
- [ ] Product Owner approval
```

## Success Criteria

### Quantitative Metrics
- All bounded contexts defined
- All entities, value objects, and aggregates documented
- All domain events defined with schemas
- All use cases documented with flows
- All invariants documented and enforced

### Qualitative Metrics
- Domain boundaries are clear
- Ubiquitous language is consistent
- Design is implementable
- Design is maintainable
- Stakeholders are aligned

## Gates

### Gate 1: Knowledge Base to Domains
- [ ] Product documentation reviewed
- [ ] Business requirements understood
- [ ] Technical constraints identified
- [ ] Architecture patterns understood

### Gate 2: Domains to Entities
- [ ] All bounded contexts defined
- [ ] Context boundaries clear
- [ ] Context relationships documented
- [ ] Ubiquitous language consistent

### Gate 3: Entities to Events
- [ ] All entities identified
- [ ] All value objects identified
- [ ] All aggregates defined
- [ ] All invariants documented

### Gate 4: Events to Use Cases
- [ ] All events defined
- [ ] Event schemas documented
- [ ] Event handlers identified
- [ ] Event flows documented

### Gate 5: Use Cases to Review
- [ ] All use cases defined
- [ ] Use case flows documented
- [ ] Error handling defined
- [ ] Acceptance criteria defined

### Gate 6: Review to Completion
- [ ] All reviews completed
- [ ] All feedback addressed
- [ ] All approvals obtained
- [ ] Documentation finalized

## Roles and Responsibilities

### Domain Architect
- Lead domain design
- Ensure DDD principles
- Validate architecture
- Approve design

### Product Owner
- Provide business requirements
- Validate business logic
- Approve use cases
- Prioritize features

### Technical Lead
- Validate technical feasibility
- Ensure implementability
- Identify constraints
- Approve design

### Developers
- Provide implementation perspective
- Identify technical issues
- Validate design patterns
- Contribute to design

## Estimated Duration

- Knowledge Base Review: 2-3 days
- Domain Identification: 3-5 days
- Entity Design: 5-7 days
- Value Object Design: 3-5 days
- Aggregate Design: 5-7 days
- Event Design: 3-5 days
- Use Case Design: 5-7 days
- Review: 3-5 days

**Total**: 4-6 weeks

## Risk Mitigation

### Common Risks

#### Unclear Domain Boundaries
- **Risk**: Contexts with unclear boundaries
- **Mitigation**: Use event storming, iterate on boundaries, get stakeholder input

#### Over-Engineering
- **Risk**: Complex design that's hard to implement
- **Mitigation**: Start simple, validate with developers, iterate based on feedback

#### Missing Events
- **Risk**: Important business facts not captured
- **Mitigation**: Systematic event discovery, review with product owners, validate with stakeholders

#### Inconsistent Language
- **Risk**: Inconsistent ubiquitous language
- **Mitigation**: Document language, review with stakeholders, maintain glossary

#### Violated Invariants
- **Risk**: Business rules not enforced
- **Mitigation**: Explicit invariant definition, validate in code, test thoroughly

## Anti-Patterns to Avoid

### Anemic Domain Model
- **Problem**: Entities with no behavior
- **Prevention**: Ensure entities have business methods that encapsulate logic

### God Aggregate
- **Problem**: Aggregates that are too large
- **Prevention**: Keep aggregates small, focused on single responsibility

### Leakage of Invariants
- **Problem**: Invariants not maintained within aggregates
- **Prevention**: Always validate invariants within aggregate before state changes

### Missing Domain Events
- **Problem**: Important business facts not captured
- **Prevention**: Identify all important business facts and create corresponding events

### Ignored Ubiquitous Language
- **Problem**: Using technical terms instead of business language
- **Prevention**: Always use business terminology in domain model

## Continuous Improvement

### Retrospective Questions
- What went well in domain design?
- What could be improved?
- Where were bottlenecks?
- What processes worked well?
- What processes need improvement?

### Process Improvements
- Update templates based on feedback
- Refine identification process based on quality
- Improve design process based on implementability
- Enhance review process based on effectiveness
- Optimize documentation based on needs

## Dependencies

### Required Skills
- domain-modeling.md
- event-storming.md

### Required Documentation
- Product documentation
- Business requirements
- Architecture documentation
- DDD patterns documentation

### Required Tools
- Modeling tools
- Documentation platform
- Collaboration tools
- Review workflow tools

### Required People
- Domain Architect
- Product Owner
- Technical Lead
- Developers