# Event Storming Workflow

## Overview
Workflow for event storming, a collaborative workshop technique for discovering domain events, commands, and policies in event-driven architectures.

## Flow

```
User Journey
    ↓
Eventos
    ↓
Comandos
    ↓
Policies
    ↓
Read Models
```

## Inputs

### Entry Requirements
- Domain models from domain design
- User journeys and use cases
- Business processes
- Domain experts availability
- Workshop preparation

### Prerequisites
- Access to event storming skill
- Access to domain models
- Access to user journeys
- Workshop space (physical or virtual)
- Domain experts available

## Outputs

### Required Deliverables
1. **Event Catalog**
   - All domain events
   - Event schemas
   - Event relationships
   - Event flows

2. **Command Catalog**
   - All commands
   - Command schemas
   - Command validation
   - Command results

3. **Policy Catalog**
   - All policies
   - Policy triggers
   - Policy actions
   - Policy side effects

4. **Read Model Catalog**
   - All read models
   - Read model schemas
   - Read model queries
   - Read model updates

## Process Steps

### Step 1: User Journey Review

#### Actions
1. Review user journeys
2. Identify user actions
3. Identify system responses
4. Identify business outcomes
5. Identify integration points

#### User Journey Analysis Template
```markdown
# User Journey Analysis

## Journey: [Journey Name]
- **Purpose**: [what the user is trying to achieve]
- **User**: [user persona]
- **Context**: [when and where this happens]

## Steps
1. **[User Action]**
   - **User Intent**: [what the user wants]
   - **System Response**: [what the system does]
   - **Business Outcome**: [what business result occurs]
   - **Data Changed**: [what data is modified]
   - **Events Produced**: [what events are emitted]

2. **[User Action]**
   - **User Intent**: [what the user wants]
   - **System Response**: [what the system does]
   - **Business Outcome**: [what business result occurs]
   - **Data Changed**: [what data is modified]
   - **Events Produced**: [what events are emitted]

## Integration Points
- [Integration 1]: [description]
- [Integration 2]: [description]

## External Systems
- [System 1]: [how it's used]
- [System 2]: [how it's used]
```

#### Quality Criteria
- [ ] User journey is complete
- [ ] User actions are clear
- [ ] System responses are defined
- [ ] Business outcomes are identified
- [ ] Events are identified

### Step 2: Event Discovery

#### Actions
1. Identify all domain events
2. Define event schemas
3. Define event relationships
4. Define event flows
5. Validate event completeness

#### Event Discovery Template
```markdown
# Event: [EventName]

## Overview
- **Purpose**: [what business fact this represents]
- **Business Meaning**: [why this event matters]
- **Published By**: [which aggregate publishes this]
- **Consumed By**: [which policies consume this]

## Trigger
- **What triggers this event**: [description]
- **Preconditions**: [what must be true]
- **Business Rule**: [what business rule causes this]

## Schema
```json
{
  "event_id": "string",
  "event_type": "[EventName]",
  "aggregate_id": "string",
  "aggregate_type": "string",
  "occurred_at": "datetime",
  "data": {
    [event-specific-data]
  },
  "metadata": {
    "event_type": "[EventName]",
    "source": "cortex",
    "version": "1.0",
    [other-metadata]
  }
}
```

## Data
- [field]: [description and type]
- [field]: [description and type]

## Consequence
- **What happens after this event**: [description]
- **Policies that react**: [list of policies]
- **Read models updated**: [list of read models]
- **External notifications**: [list of notifications]

## Relationships
- **Preceded by**: [events that must happen before]
- **Followed by**: [events that happen after]
- **Correlated with**: [related events]

## Validation
- [ ] Event represents business fact
- [ ] Event is in past tense
- [ ] Event is immutable
- [ ] Event contains necessary data
- [ ] Event is properly versioned
```

#### Event Discovery Checklist
```markdown
## Event Discovery Checklist

### Event Identification
- [ ] All business facts identified
- [ ] All state changes identified
- [ ] All cross-domain communications identified
- [ ] All audit requirements identified

### Event Definition
- [ ] Event name is clear and descriptive
- [ ] Event is in past tense
- [ ] Event schema is complete
- [ ] Event data is necessary
- [ ] Event metadata is complete

### Event Validation
- [ ] Event represents business fact
- [ ] Event is immutable
- [ ] Event is versioned
- [ ] Event is documented
- [ ] Event is testable
```

#### Quality Criteria
- [ ] All domain events identified
- [ ] Event schemas are complete
- [ ] Event relationships are documented
- [ ] Event flows are defined
- [ ] Events are validated

### Step 3: Command Discovery

#### Actions
1. Identify all commands
2. Define command schemas
3. Define command validation
4. Define command results
5. Validate command completeness

#### Command Discovery Template
```markdown
# Command: [CommandName]

## Overview
- **Purpose**: [what intention this represents]
- **Who can execute**: [who can run this command]
- **Why needed**: [why this command is necessary]

## Schema
```typescript
interface [CommandName] {
  [parameter]: [type];
  [parameter]: [type];
  // ... other parameters
}
```

## Parameters
- [parameter]: [description, type, constraints]
- [parameter]: [description, type, constraints]

## Validation
### Required Fields
- [field]: [must be present]
- [field]: [must be present]

### Field Constraints
- [field]: [constraint description]
- [field]: [constraint description]

### Business Rules
- [rule 1]: [description and validation]
- [rule 2]: [description and validation]

### Access Control
- [permission]: [who can execute]

## Result
### Success
- **Events Produced**: [list of events]
- **Success Conditions**: [what must be true]
- **Return Value**: [what is returned]

### Failure
- **Error Conditions**: [what can go wrong]
- **Error Handling**: [how errors are handled]
- **User Feedback**: [what user sees]

## Side Effects
- **State Changes**: [what state is modified]
- **External Calls**: [what external systems are called]
- **Notifications**: [what notifications are sent]

## Implementation
- **Aggregate**: [which aggregate handles this]
- **Method**: [which method is called]
- **Validation**: [how validation is performed]
- **Events**: [what events are emitted]
```

#### Command Discovery Checklist
```markdown
## Command Discovery Checklist

### Command Identification
- [ ] All user intentions identified
- [ ] All system actions identified
- [ ] All external triggers identified
- [ ] All automation triggers identified

### Command Definition
- [ ] Command name is clear and descriptive
- [ ] Command is in imperative mood
- [ ] Command parameters are complete
- [ ] Command validation is defined
- [ ] Command result is clear

### Command Validation
- [ ] Input validation is complete
- [ ] Business rules are enforced
- [ ] Access control is defined
- [ ] Error handling is specified
- [ ] Side effects are documented
```

#### Quality Criteria
- [ ] All commands identified
- [ ] Command schemas are complete
- [ ] Command validation is defined
- [ ] Command results are clear
- [ ] Commands are validated

### Step 4: Policy Discovery

#### Actions
1. Identify all policies
2. Define policy triggers
3. Define policy actions
4. Define policy side effects
5. Validate policy completeness

#### Policy Discovery Template
```markdown
# Policy: [PolicyName]

## Overview
- **Purpose**: [what business rule this enforces]
- **Why needed**: [why this policy is necessary]
- **Value provided**: [what value this provides]

## Trigger
- **Event**: [which event triggers this]
- **Conditions**: [when this policy runs]
- **Frequency**: [how often this runs]

## Action
### Business Logic
1. [Step 1]: [description]
2. [Step 2]: [description]
3. [Step 3]: [description]

### State Changes
- [Change 1]: [description]
- [Change 2]: [description]

## Events Produced
- [Event 1]: [when and why produced]
- [Event 2]: [when and why produced]

## External Calls
- [Call 1]: [description, error handling]
- [Call 2]: [description, error handling]

## Idempotency
- **How ensured**: [description]
- **Duplicate detection**: [how duplicates are detected]
- **Multiple executions**: [what happens if run multiple times]

## Error Handling
- [Error condition]: [how handled]
- [Error condition]: [how handled]
- [Error condition]: [how handled]

## Observability
- **Metrics**: [what metrics are tracked]
- **Logging**: [what is logged]
- **Tracing**: [how tracing is implemented]

## Performance
- **Expected duration**: [how long this takes]
- **Resource usage**: [what resources are used]
- **Optimization**: [how this is optimized]
```

#### Policy Discovery Checklist
```markdown
## Policy Discovery Checklist

### Policy Identification
- [ ] All business rules identified
- [ ] All reaction patterns identified
- [ ] All automation needs identified
- [ ] All integration needs identified

### Policy Definition
- [ ] Policy name is clear and descriptive
- [ ] Policy trigger is defined
- [ ] Policy action is complete
- [ ] Policy events are identified
- [ ] Policy error handling is specified

### Policy Validation
- [ ] Policy is idempotent
- [ ] Policy is independent
- [ ] Policy error handling is complete
- [ ] Policy observability is defined
- [ ] Policy performance is considered
```

#### Quality Criteria
- [ ] All policies identified
- [ ] Policy triggers are defined
- [ ] Policy actions are complete
- [ ] Policy side effects are documented
- [ ] Policies are validated

### Step 5: Read Model Discovery

#### Actions
1. Identify all read models
2. Define read model schemas
3. Define read model queries
4. Define read model updates
5. Validate read model completeness

#### Read Model Discovery Template
```markdown
# Read Model: [ReadModelName]

## Overview
- **Purpose**: [what queries this supports]
- **Who uses this**: [which components use this]
- **Why needed**: [why this optimization is necessary]

## Schema
```typescript
interface [ReadModelName] {
  [field]: [type];
  [field]: [type];
  // ... other fields
  
  // Indexes
  indexes: {
    [index-field]: [index-type];
  };
}
```

## Fields
- [field]: [description, type, purpose]
- [field]: [description, type, purpose]

## Queries Supported
### Query 1: [Query Name]
- **Purpose**: [what this query does]
- **Parameters**: [parameters]
- **Filters**: [available filters]
- **Sorting**: [available sorting]
- **Pagination**: [pagination support]
- **Performance**: [expected performance]

### Query 2: [Query Name]
- **Purpose**: [what this query does]
- **Parameters**: [parameters]
- **Filters**: [available filters]
- **Sorting**: [available sorting]
- **Pagination**: [pagination support]
- **Performance**: [expected performance]

## Updated By Events
### [Event 1]
- **How updates**: [description of update logic]
- **Fields affected**: [which fields are updated]
- **Update strategy**: [how update is applied]

### [Event 2]
- **How updates**: [description of update logic]
- **Fields affected**: [which fields are updated]
- **Update strategy**: [how update is applied]

## Update Strategy
- **How updates are applied**: [description]
- **How consistency is ensured**: [description]
- **How conflicts are resolved**: [description]
- **Update frequency**: [how often updates occur]

## Performance
- **Expected query latency**: [target latency]
- **Expected update latency**: [target latency]
- **Data size**: [expected data size]
- **Optimization strategies**: [optimizations]

## Versioning
- **Current version**: [version number]
- **Migration strategy**: [how migrations are handled]
- **Backward compatibility**: [compatibility approach]
```

#### Read Model Discovery Checklist
```markdown
## Read Model Discovery Checklist

### Read Model Identification
- [ ] All query requirements identified
- [ ] All reporting needs identified
- [ ] All UI data needs identified
- [ ] All integration data needs identified

### Read Model Definition
- [ ] Read model name is clear
- [ ] Read model schema is complete
- [ ] Queries are specified
- [ ] Updates are defined
- [ ] Performance is considered

### Read Model Validation
- [ ] Read model supports queries
- [ ] Update strategy is defined
- [ ] Performance is acceptable
- [ ] Versioning is considered
- [ ] Consistency is ensured
```

#### Quality Criteria
- [ ] All read models identified
- [ ] Read model schemas are complete
- [ ] Read model queries are specified
- [ ] Read model updates are defined
- [ ] Read models are validated

### Step 6: Event Flow Documentation

#### Actions
1. Document event flows
2. Create flow diagrams
3. Identify dependencies
4. Validate flow completeness
5. Document error handling

#### Event Flow Template
```markdown
# Event Flow: [FlowName]

## Purpose
- **What process**: [what business process this represents]
- **End-to-end flow**: [complete flow description]
- **Who initiates**: [who starts this flow]

## Flow Steps
1. **[CommandName]**
   - Triggered by: [who/what]
   - Validates: [validation rules]
   - Produces: [EventName]
   - Duration: [expected duration]

2. **[EventName]**
   - Published by: [aggregate]
   - Contains: [data summary]
   - Consumed by: [policies]
   - Latency: [expected latency]

3. **[PolicyName]**
   - Triggered by: [EventName]
   - Executes: [action summary]
   - Produces: [NewEventName]
   - Duration: [expected duration]

4. **[NewEventName]**
   - Published by: [policy]
   - Contains: [data summary]
   - Updates: [ReadModelName]
   - Latency: [expected latency]

## Error Handling
- **[Step 1] errors**: [how handled, what happens]
- **[Step 2] errors**: [how handled, what happens]
- **[Step 3] errors**: [how handled, what happens]

## Performance
- **Expected duration**: [total expected duration]
- **Bottlenecks**: [potential bottlenecks]
- **Optimization opportunities**: [optimizations]

## Observability
- **Metrics**: [what metrics are tracked]
- **Logging**: [what is logged]
- **Tracing**: [how tracing is implemented]

## Dependencies
- **Upstream dependencies**: [what this depends on]
- **Downstream consumers**: [what depends on this]
- **External systems**: [external systems involved]
```

#### Quality Criteria
- [ ] All event flows documented
- [ ] Flow diagrams created
- [ ] Dependencies identified
- [ ] Error handling documented
- [ ] Observability defined

## Success Criteria

### Quantitative Metrics
- All domain events identified and documented
- All commands identified and documented
- All policies identified and documented
- All read models identified and documented
- All event flows documented

### Qualitative Metrics
- Events represent important business facts
- Commands represent user intentions
- Policies enforce business rules
- Read models support queries
- Event flows are complete

## Gates

### Gate 1: User Journey to Events
- [ ] User journeys reviewed
- [ ] User actions identified
- [ ] System responses defined
- [ ] Business outcomes identified

### Gate 2: Events to Commands
- [ ] All domain events identified
- [ ] Event schemas defined
- [ ] Event relationships documented
- [ ] Event completeness validated

### Gate 3: Commands to Policies
- [ ] All commands identified
- [ ] Command schemas defined
- [ ] Command validation defined
- [ ] Command results defined

### Gate 4: Policies to Read Models
- [ ] All policies identified
- [ ] Policy triggers defined
- [ ] Policy actions defined
- [ ] Policy side effects documented

### Gate 5: Read Models to Completion
- [ ] All read models identified
- [ ] Read model schemas defined
- [ ] Read model queries specified
- [ ] Read model updates defined

## Roles and Responsibilities

### Facilitator
- Facilitate workshop
- Keep focus on objectives
- Ensure all perspectives heard
- Document decisions

### Domain Expert
- Provide business knowledge
- Validate events and policies
- Identify edge cases
- Ensure business rules enforced

### Developer
- Provide technical perspective
- Validate implementability
- Identify technical issues
- Suggest optimizations

### Product Owner
- Prioritize features
- Validate business value
- Ensure user needs met
- Approve final design

### Architect
- Ensure architectural alignment
- Validate patterns
- Identify architectural issues
- Approve final design

## Estimated Duration

- User Journey Review: 1-2 days
- Event Discovery: 2-3 days
- Command Discovery: 2-3 days
- Policy Discovery: 2-3 days
- Read Model Discovery: 2-3 days
- Event Flow Documentation: 2-3 days

**Total**: 2-3 weeks

## Risk Mitigation

### Common Risks

#### Missing Events
- **Risk**: Important business facts not captured
- **Mitigation**: Systematic review of user journeys, iterate on event discovery

#### Complex Policies
- **Risk**: Policies that are too complex
- **Mitigation**: Keep policies focused, split complex policies

#### Tightly Coupled Events
- **Risk**: Events that depend on each other
- **Mitigation**: Design events to be independent, use correlation IDs

#### Non-Idempotent Policies
- **Risk**: Policies that have side effects when run multiple times
- **Mitigation**: Ensure all policies are idempotent, detect duplicates

#### Missing Read Models
- **Risk**: Queries inefficient because no read models
- **Mitigation**: Identify all query requirements, create appropriate read models

## Anti-Patterns to Avoid

### Event Explosion
- **Problem**: Too many fine-grained events
- **Prevention**: Focus on important business facts, combine related events

### Missing Events
- **Problem**: Important business facts not captured
- **Prevention**: Systematically review all business processes

### Complex Policies
- **Problem**: Policies that do too much
- **Prevention**: Keep policies focused, split complex policies

### Undefined Error Handling
- **Problem**: No clear error handling
- **Prevention**: Define error handling for all events, commands, and policies

### No Observability
- **Problem**: No way to track event processing
- **Prevention**: Add logging, metrics, and tracing

## Continuous Improvement

### Retrospective Questions
- What went well in event storming?
- What could be improved?
- Where were bottlenecks?
- What processes worked well?
- What processes need improvement?

### Process Improvements
- Update templates based on feedback
- Refine discovery process based on quality
- Improve documentation process based on gaps
- Enhance review process based on effectiveness

## Dependencies

### Required Skills
- event-storming.md

### Required Documentation
- Domain models
- User journeys
- Use cases
- Business processes

### Required Tools
- Collaboration tools (physical or virtual)
- Diagramming tools
- Documentation platform
- Event modeling tools

### Required People
- Facilitator
- Domain Expert
- Developer
- Product Owner
- Architect