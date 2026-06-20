# Event Storming Skill

## Overview
This skill defines the methodology for event storming, a collaborative workshop technique for discovering domain events, commands, and policies in event-driven architectures.

## Objectives

1. Identify domain events that represent business facts
2. Discover commands that trigger events
3. Define policies that react to events
4. Create read models for querying
5. Establish event-driven communication patterns
6. Document event schemas and contracts

## Responsibilities

### Primary Responsibilities
- Facilitate event storming sessions
- Identify and document domain events
- Discover and document commands
- Define and document policies
- Create and document read models
- Establish event contracts

### Secondary Responsibilities
- Ensure event consistency
- Validate event completeness
- Identify event dependencies
- Document event flows

## Expected Inputs

### Input Sources
1. **Domain Models**
   - Bounded contexts
   - Aggregates
   - Use cases
   - Business rules

2. **User Journeys**
   - User stories
   - User flows
   - User scenarios
   - User goals

3. **Business Processes**
   - Business workflows
   - Business rules
   - Business policies
   - Business constraints

### Input Validation
- Domain models must be complete
- User journeys must be realistic
- Business processes must be clear
- All stakeholders must be represented

## Expected Outputs

### Required Artifacts
1. **Event Catalog** - All domain events with schemas
2. **Command Catalog** - All commands with parameters
3. **Policy Catalog** - All policies with triggers
4. **Read Model Catalog** - All read models with queries
5. **Event Flow Diagrams** - Visual representation of event flows
6. **Event Contracts** - Event schemas and versions

## Event Storming Process

### Phase 1: Preparation

#### Setup
1. Define workshop scope and objectives
2. Identify participants and roles
3. Prepare workspace (physical or virtual)
4. Gather domain models and user journeys
5. Set timebox for workshop (typically 2-4 hours)

#### Roles
- **Facilitator**: Guides the workshop, keeps focus
- **Domain Expert**: Provides business knowledge
- **Developer**: Provides technical perspective
- **Product Owner**: Prioritizes and validates
- **Architect**: Ensures architectural alignment

#### Materials Needed
- Sticky notes (different colors for different elements)
- Markers
- Whiteboard or virtual collaboration tool
- Domain models and user journeys
- Timer

### Phase 2: Domain Events (Orange Sticky Notes)

#### Event Discovery Process
1. Start with user journeys
2. Ask "What happened?" at each step
3. Write events in past tense
4. Use business language
5. Place events in chronological order

#### Event Characteristics
- Represents a business fact
- Is in the past tense
- Is named with a verb
- Is immutable
- Is published by an aggregate

#### Event Naming Convention
```
[Aggregate][Action]Completed
[Aggregate][Action]Failed
[Aggregate]Created
[Aggregate]Updated
[Aggregate]Deleted
[Aggregate]StateChanged
```

#### Event Examples
- GoalCreated
- GoalProgressUpdated
- GoalAchieved
- HabitCompleted
- HabitStreakUpdated
- FlowStateChanged
- CoachingSessionStarted
- UserPreferencesUpdated

#### Event Definition Template
```markdown
## [EventName]

### Purpose
- [What business fact does this represent?]
- [Why is this event important?]
- [Who needs to know about this?]

### Trigger
- [What causes this event?]
- [Which aggregate publishes this?]
- [Under what conditions?]

### Consequence
- [What happens after this event?]
- [Which policies react to this?]
- [What read models are updated?]

### Data
```json
{
  "event_id": "string",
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

### Domains Impacted
- [Which domains consume this event?]
- [What do they do with it?]
- [How does it affect them?]

### Versioning
- [Current version]
- [Changes from previous versions]
- [Migration strategy]
```

#### Quality Criteria
- [ ] Event is in past tense
- [ ] Event represents business fact
- [ ] Event has clear purpose
- [ ] Event has defined trigger
- [ ] Event has clear consequence
- [ ] Event schema is complete
- [ ] Event domains are identified

### Phase 3: Commands (Blue Sticky Notes)

#### Command Discovery Process
1. Ask "What triggered this event?"
2. Identify user or system actions
3. Write commands in imperative mood
4. Use business language
5. Place commands before events

#### Command Characteristics
- Represents an intention
- Is in imperative mood
- Is named with a verb
- Has parameters
- Is validated before execution

#### Command Naming Convention
```
Create[Aggregate]
Update[Aggregate]
Delete[Aggregate]
[Action][Aggregate]
```

#### Command Examples
- CreateGoal
- UpdateGoalProgress
- CompleteHabit
- StartCoachingSession
- UpdateUserPreferences
- TriggerFlowState

#### Command Definition Template
```markdown
## [CommandName]

### Purpose
- [What intention does this represent?]
- [Who can execute this?]
- [Why is this command needed?]

### Parameters
```typescript
interface [CommandName] {
  [parameter]: [type];
  [parameter]: [type];
  // ... other parameters
}
```

### Validation Rules
- [Required fields]
- [Field constraints]
- [Business rules]
- [Access control]

### Result
- [Which event(s) does this produce?]
- [What are the success conditions?]
- [What are the failure conditions?]

### Error Handling
- [How are validation errors handled?]
- [How are business rule violations handled?]
- [How are system errors handled?]

### Side Effects
- [What else happens when this executes?]
- [What external systems are affected?]
- [What data is modified?]
```

#### Quality Criteria
- [ ] Command is in imperative mood
- [ ] Command has clear purpose
- [ ] Command parameters are complete
- [ ] Command validation is defined
- [ ] Command result is clear
- [ ] Error handling is specified

### Phase 4: Policies (Green Sticky Notes)

#### Policy Discovery Process
1. Ask "What should happen when this event occurs?"
2. Identify business rules and reactions
3. Write policies as "When [event], then [action]"
4. Use business language
5. Place policies after events

#### Policy Characteristics
- Reacts to events
- Enforces business rules
- May emit new events
- Is idempotent
- Is independent

#### Policy Naming Convention
```
When[Event]Then[Action]
[PolicyName]Policy
```

#### Policy Examples
- WhenGoalCreatedThenSendWelcomeEmail
- WhenHabitCompletedThenUpdateStreak
- WhenFlowStateEnteredThenMinimizeDistractions
- WhenCoachingSessionStartedThenInitializeContext

#### Policy Definition Template
```markdown
## [PolicyName]

### Trigger
- [Which event triggers this policy?]
- [What are the conditions?]
- [How is the event identified?]

### Purpose
- [What business rule does this enforce?]
- [Why is this policy needed?]
- [What value does it provide?]

### Action
- [What happens when triggered?]
- [What business logic is executed?]
- [What state changes occur?]

### Events Produced
- [What events does this policy produce?]
- [When are they produced?]
- [What data do they contain?]

### External Calls
- [What external systems are called?]
- [What APIs are used?]
- [How are failures handled?]

### Idempotency
- [How is idempotency ensured?]
- [What happens if policy runs multiple times?]
- [How are duplicates detected?]

### Error Handling
- [How are errors handled?]
- [What happens if action fails?]
- [How is failure communicated?]

### Observability
- [What metrics are tracked?]
- [What is logged?]
- [How is policy performance measured?]
```

#### Quality Criteria
- [ ] Policy has clear trigger
- [ ] Policy has defined action
- [ ] Policy is idempotent
- [ ] Policy error handling is defined
- [ ] Policy observability is specified

### Phase 5: Read Models (Yellow Sticky Notes)

#### Read Model Discovery Process
1. Ask "What data do users need to query?"
2. Identify query requirements
3. Design optimized data structures
4. Use business language
5. Place read models separately

#### Read Model Characteristics
- Optimized for queries
- Denormalized data
- Updated by events
- Immutable updates
- Versioned

#### Read Model Naming Convention
```
[Domain]ReadModel
[Aggregate]ListView
[Aggregate]DetailView
[Aggregate]Summary
```

#### Read Model Examples
- GoalReadModel
- HabitListView
- UserProgressSummary
- CoachingSessionDetailView

#### Read Model Definition Template
```markdown
## [ReadModelName]

### Purpose
- [What queries does this support?]
- [Who uses this read model?]
- [Why is this optimization needed?]

### Data Structure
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

### Queries Supported
- [Query 1]
  - [Parameters]
  - [Filters]
  - [Sorting]
  - [Pagination]

- [Query 2]
  - [Parameters]
  - [Filters]
  - [Sorting]
  - [Pagination]

### Updated By Events
- [Event 1]
  - [How does it update the read model?]
  - [What fields are affected?]

- [Event 2]
  - [How does it update the read model?]
  - [What fields are affected?]

### Update Strategy
- [How are updates applied?]
- [How is consistency ensured?]
- [How are conflicts resolved?]

### Performance
- [Expected query latency]
- [Expected update latency]
- [Optimization strategies]

### Versioning
- [Current version]
- [Migration strategy]
- [Backward compatibility]
```

#### Quality Criteria
- [ ] Read model has clear purpose
- [ ] Queries are specified
- [ ] Update events are identified
- [ ] Update strategy is defined
- [ ] Performance is considered

### Phase 6: Event Flows

#### Event Flow Creation Process
1. Connect commands to events
2. Connect events to policies
3. Connect policies to new commands/events
4. Identify dependencies
5. Document flows

#### Event Flow Diagram Elements
- **Commands**: Blue rectangles
- **Events**: Orange circles
- **Policies**: Green diamonds
- **Read Models**: Yellow rectangles
- **Arrows**: Show flow and dependencies

#### Event Flow Examples
```
CreateGoal → GoalCreated → WhenGoalCreatedThenInitializeProgress
                                                    ↓
                                            CreateGoalProgress

CompleteHabit → HabitCompleted → WhenHabitCompletedThenUpdateStreak
                                                     ↓
                                            HabitStreakUpdated
```

#### Event Flow Documentation Template
```markdown
## [FlowName]

### Purpose
- [What business process does this represent?]
- [What is the end-to-end flow?]
- [Who initiates this flow?]

### Flow Steps
1. **[CommandName]**
   - Triggered by: [who/what]
   - Validates: [validation rules]
   - Produces: [EventName]

2. **[EventName]**
   - Published by: [aggregate]
   - Contains: [data]
   - Consumed by: [policies]

3. **[PolicyName]**
   - Triggered by: [EventName]
   - Executes: [action]
   - Produces: [NewEventName]

4. **[NewEventName]**
   - Published by: [policy]
   - Contains: [data]
   - Updates: [ReadModelName]

### Error Handling
- [Step 1 errors]: [how handled]
- [Step 2 errors]: [how handled]
- [Step 3 errors]: [how handled]

### Performance
- [Expected duration]
- [Bottlenecks]
- [Optimization opportunities]

### Observability
- [Metrics to track]
- [Logging requirements]
- [Tracing requirements]
```

#### Quality Criteria
- [ ] Flow has clear purpose
- [ ] All steps are documented
- [ ] Error handling is specified
- [ ] Performance is considered
- [ ] Observability is defined

## Event Schema Definition

### Event Schema Template
```typescript
interface DomainEvent {
  event_id: string;
  event_type: string;
  aggregate_id: string;
  aggregate_type: string;
  occurred_at: DateTime;
  data: EventData;
  metadata: EventMetadata;
}

interface [EventName]Data {
  [field]: [type];
  [field]: [type];
  // ... event-specific fields
}

interface [EventName] extends DomainEvent {
  event_type: "[EventName]";
  data: [EventName]Data;
}
```

### Event Schema Validation Rules
- All required fields present
- All fields have correct types
- All field values are valid
- All timestamps are in UTC
- All IDs are valid

### Event Schema Versioning
1. Never change existing fields
2. Add new fields at the end
3. Maintain backward compatibility
4. Document breaking changes
5. Provide migration path

## Mandatory Checklist

### Before Starting Event Storming
- [ ] Domain models reviewed
- [ ] User journeys documented
- [ ] Participants identified
- [ ] Workspace prepared
- [ ] Timebox set

### During Event Storming
- [ ] All domain events identified
- [ ] All commands identified
- [ ] All policies identified
- [ ] All read models identified
- [ ] All event flows documented
- [ ] All event schemas defined
- [ ] All policies defined

### Before Completing Event Storming
- [ ] All events have clear purpose
- [ ] All commands have clear validation
- [ ] All policies are idempotent
- [ ] All read models are optimized
- [ ] All flows are complete
- [ ] All schemas are versioned
- [ ] All error handling is defined
- [ ] All observability is specified

## Anti-Patterns to Avoid

### Event Explosion
- **Problem**: Creating too many fine-grained events
- **Prevention**: Focus on important business facts, combine related events

### Missing Events
- **Problem**: Important business facts not captured
- **Prevention**: Systematically review all business processes and user journeys

### Complex Policies
- **Problem**: Policies that do too much
- **Prevention**: Keep policies focused, split complex policies into smaller ones

### Tightly Coupled Events
- **Problem**: Events that depend on each other
- **Prevention**: Design events to be independent, use correlation IDs for relationships

### Non-Idempotent Policies
- **Problem**: Policies that have side effects when run multiple times
- **Prevention**: Ensure all policies are idempotent, detect duplicates

### Missing Read Models
- **Problem**: Queries inefficient because no read models
- **Prevention**: Identify all query requirements and create appropriate read models

### Undefined Error Handling
- **Problem**: No clear error handling for events or policies
- **Prevention**: Define error handling for all events, commands, and policies

### No Observability
- **Problem**: No way to track event processing
- **Prevention**: Add logging, metrics, and tracing to all event processing

## Validation Criteria

### Automated Validation
- All event schemas are valid
- All command schemas are valid
- All events have unique IDs
- All events have timestamps
- All events have metadata

### Manual Validation
- Events represent important business facts
- Commands represent user intentions
- Policies enforce business rules
- Read models support queries
- Event flows are complete
- Error handling is comprehensive
- Observability is adequate

## Event Quality Metrics

### Completeness Metrics
- Percentage of business processes with events (target: 100%)
- Percentage of user journeys with events (target: 100%)
- Percentage of commands with validation (target: 100%)
- Percentage of policies with error handling (target: 100%)

### Consistency Metrics
- Percentage of events with clear triggers (target: 100%)
- Percentage of events with clear consequences (target: 100%)
- Percentage of policies that are idempotent (target: 100%)
- Percentage of read models with update strategies (target: 100%)

### Maintainability Metrics
- Average event schema complexity (target: < 10 fields)
- Average policy complexity (target: < 5 actions)
- Average read model query latency (target: < 100ms)
- Average event processing latency (target: < 50ms)