# Agent Design Workflow

## Overview
Workflow for designing AI agents for Cortex, ensuring agents have clear responsibilities, proper context, effective memory, and comprehensive observability.

## Flow

```
Domínio
    ↓
Objetivo
    ↓
Inputs
    ↓
Outputs
    ↓
Tools
    ↓
Memory
    ↓
Observability
```

## Inputs

### Entry Requirements
- Domain model from domain design
- Business requirements
- User stories and use cases
- Technical constraints
- Architecture patterns

### Prerequisites
- Access to agent design skill
- Access to domain models
- Access to business requirements
- Understanding of agent patterns
- Understanding of Cortex architecture

## Outputs

### Required Deliverables
1. **Agent Specification**
   - Agent purpose and responsibilities
   - Agent inputs and outputs
   - Agent tools and capabilities
   - Agent memory strategy

2. **Agent Interface**
   - Agent API definition
   - Agent context structure
   - Agent response structure
   - Agent error handling

3. **Agent Implementation Plan**
   - Implementation approach
   - Testing strategy
   - Integration points
   - Deployment strategy

## Process Steps

### Step 1: Domain Analysis

#### Actions
1. Review domain model
2. Identify agent responsibilities
3. Define agent boundaries
4. Identify agent collaborations
5. Validate agent necessity

#### Domain Analysis Template
```markdown
# Agent Domain Analysis

## Domain Context
- **Domain**: [which domain this agent belongs to]
- **Context**: [context within domain]
- **Responsibilities**: [what this agent is responsible for]

## Business Problem
- **Problem**: [what problem this agent solves]
- **Users**: [who uses this agent]
- **Value**: [what value this agent provides]

## Domain Concepts
- **Concept 1**: [description, relevance to agent]
- **Concept 2**: [description, relevance to agent]
- **Concept 3**: [description, relevance to agent]

## Domain Events
- **Event 1**: [how agent uses this event]
- **Event 2**: [how agent uses this event]
- **Event 3**: [how agent uses this event]

## Collaborations
- **Upstream**: [who provides input to this agent]
- **Downstream**: [who consumes output from this agent]
- **Peers**: [other agents this works with]

## Constraints
- **Technical**: [technical constraints]
- **Business**: [business constraints]
- **Ethical**: [ethical constraints]
```

#### Quality Criteria
- [ ] Domain is well-understood
- [ ] Responsibilities are clear
- [ ] Boundaries are defined
- [ ] Collaborations are identified
- [ ] Constraints are documented

### Step 2: Purpose Definition

#### Actions
1. Define agent purpose
2. Define agent objectives
3. Define agent success criteria
4. Define agent boundaries
5. Validate agent necessity

#### Purpose Definition Template
```markdown
# Agent Purpose Definition

## Agent Name
[agent-name]

## Purpose Statement
[Clear, concise statement of what this agent does]

## Objectives
1. **[Objective 1]**
   - Description: [what this achieves]
   - Success Criteria: [how to measure success]
   - Priority: [high/medium/low]

2. **[Objective 2]**
   - Description: [what this achieves]
   - Success Criteria: [how to measure success]
   - Priority: [high/medium/low]

## Success Criteria
- **Criteria 1**: [measurable outcome]
- **Criteria 2**: [measurable outcome]
- **Criteria 3**: [measurable outcome]

## Boundaries
### What Agent Does
- [Capability 1]: [description]
- [Capability 2]: [description]
- [Capability 3]: [description]

### What Agent Doesn't Do
- [Out of scope 1]: [why not in scope]
- [Out of scope 2]: [why not in scope]
- [Out of scope 3]: [why not in scope]

## Non-Goals
- [Non-goal 1]: [why this is not a goal]
- [Non-goal 2]: [why this is not a goal]
```

#### Quality Criteria
- [ ] Purpose is clear and specific
- [ ] Objectives are measurable
- [ ] Success criteria are defined
- [ ] Boundaries are explicit
- [ ] Non-goals are documented

### Step 3: Input Design

#### Actions
1. Identify all inputs
2. Define input schemas
3. Define input validation
4. Define input processing
5. Validate input completeness

#### Input Design Template
```markdown
# Agent Input Design

## Input Sources
1. **[Source 1]**
   - Type: [user input, system input, event, etc.]
   - Format: [data format]
   - Frequency: [how often received]
   - Validation: [how validated]

2. **[Source 2]**
   - Type: [user input, system input, event, etc.]
   - Format: [data format]
   - Frequency: [how often received]
   - Validation: [how validated]

## Context Structure
```python
@dataclass
class AgentContext:
    """Context provided to agent."""
    user_id: str
    session_id: str
    conversation_history: List[Dict]
    user_profile: Dict[str, Any]
    current_state: Dict[str, Any]
    metadata: Dict[str, Any]
    timestamp: datetime
```

## Context Fields
- **user_id**: [description, purpose, source]
- **session_id**: [description, purpose, source]
- **conversation_history**: [description, purpose, source]
- **user_profile**: [description, purpose, source]
- **current_state**: [description, purpose, source]
- **metadata**: [description, purpose, source]
- **timestamp**: [description, purpose, source]

## Input Validation
### Required Fields
- [field]: [must be present, validation rules]
- [field]: [must be present, validation rules]

### Optional Fields
- [field]: [may be present, default value]
- [field]: [may be present, default value]

### Business Rules
- [rule 1]: [description, validation logic]
- [rule 2]: [description, validation logic]

## Input Processing
1. **[Step 1]**
   - Purpose: [what this step does]
   - Validation: [what is validated]
   - Transformation: [how data is transformed]

2. **[Step 2]**
   - Purpose: [what this step does]
   - Validation: [what is validated]
   - Transformation: [how data is transformed]
```

#### Quality Criteria
- [ ] All inputs identified
- [ ] Input schemas are complete
- [ ] Input validation is defined
- [ ] Input processing is specified
- [ ] Context is comprehensive

### Step 4: Output Design

#### Actions
1. Identify all outputs
2. Define output schemas
3. Define output formatting
4. Define output delivery
5. Validate output completeness

#### Output Design Template
```markdown
# Agent Output Design

## Output Types
1. **[Output Type 1]**
   - Purpose: [what this output achieves]
   - Format: [data format]
   - Delivery: [how delivered]
   - Frequency: [how often produced]

2. **[Output Type 2]**
   - Purpose: [what this output achieves]
   - Format: [data format]
   - Delivery: [how delivered]
   - Frequency: [how often produced]

## Response Structure
```python
@dataclass
class AgentResponse:
    """Response from agent execution."""
    success: bool
    data: Dict[str, Any]
    errors: List[str]
    agent_name: str
    operation: str
    duration_ms: int
    context_used: Dict[str, Any]
```

## Response Fields
- **success**: [description, purpose, values]
- **data**: [description, purpose, structure]
- **errors**: [description, purpose, format]
- **agent_name**: [description, purpose, source]
- **operation**: [description, purpose, source]
- **duration_ms**: [description, purpose, calculation]
- **context_used**: [description, purpose, contents]

## Output Formatting
### Success Response
- **Format**: [response format]
- **Content**: [what is included]
- **Structure**: [how organized]

### Error Response
- **Format**: [response format]
- **Content**: [what is included]
- **Structure**: [how organized]

## Output Delivery
- **Synchronous**: [when delivered synchronously]
- **Asynchronous**: [when delivered asynchronously]
- **Event**: [when published as event]
- **Notification**: [when notification sent]

## Error Handling
- **[Error Type 1]**: [how handled, what returned]
- **[Error Type 2]**: [how handled, what returned]
- **[Error Type 3]**: [how handled, what returned]
```

#### Quality Criteria
- [ ] All outputs identified
- [ ] Output schemas are complete
- [ ] Output formatting is defined
- [ ] Output delivery is specified
- [ ] Error handling is comprehensive

### Step 5: Tool Design

#### Actions
1. Identify required tools
2. Define tool interfaces
3. Define tool usage patterns
4. Define tool error handling
5. Validate tool completeness

#### Tool Design Template
```markdown
# Agent Tool Design

## Tool Catalog
1. **[Tool Name 1]**
   - Purpose: [what this tool does]
   - Interface: [tool interface]
   - Usage: [how used]
   - Error Handling: [how errors handled]

2. **[Tool Name 2]**
   - Purpose: [what this tool does]
   - Interface: [tool interface]
   - Usage: [how used]
   - Error Handling: [how errors handled]

## Tool Interface Template
```python
from abc import ABC, abstractmethod
from typing import Dict, Any

class ToolInterface(ABC):
    """Interface for agent tools."""
    
    @abstractmethod
    async def execute(
        self,
        parameters: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Execute tool operation.
        
        Args:
            parameters: Tool-specific parameters
            
        Returns:
            Tool execution result
            
        Raises:
            ToolExecutionError: If tool execution fails
        """
        pass
    
    @abstractmethod
    def validate_parameters(
        self,
        parameters: Dict[str, Any]
    ) -> bool:
        """
        Validate tool parameters.
        
        Args:
            parameters: Parameters to validate
            
        Returns:
            True if parameters are valid
            
        Raises:
            ValidationError: If parameters are invalid
        """
        pass
```

## Tool Usage Patterns
### Pattern 1: [Pattern Name]
- **When to use**: [when this pattern is appropriate]
- **How to use**: [step-by-step usage]
- **Example**: [example usage]

### Pattern 2: [Pattern Name]
- **When to use**: [when this pattern is appropriate]
- **How to use**: [step-by-step usage]
- **Example**: [example usage]

## Tool Error Handling
- **[Tool Name 1]**: [error types, handling strategy]
- **[Tool Name 2]**: [error types, handling strategy]
- **[Tool Name 3]**: [error types, handling strategy]

## Tool Selection Criteria
- **Capability**: [what capability needed]
- **Performance**: [performance requirements]
- **Reliability**: [reliability requirements]
- **Security**: [security requirements]
```

#### Quality Criteria
- [ ] All required tools identified
- [ ] Tool interfaces are defined
- [ ] Tool usage patterns are documented
- [ ] Tool error handling is specified
- [ ] Tool selection is justified

### Step 6: Memory Design

#### Actions
1. Identify memory requirements
2. Define memory types
3. Define memory strategy
4. Define memory operations
5. Validate memory completeness

#### Memory Design Template
```markdown
# Agent Memory Design

## Memory Requirements
- **What to remember**: [what the agent needs to remember]
- **How long to remember**: [retention period]
- **How much to remember**: [storage requirements]
- **When to forget**: [expiration policy]

## Memory Types
### Short-term Memory
- **Purpose**: [what short-term memory is for]
- **Duration**: [how long it lasts]
- **Capacity**: [how much it can hold]
- **Content**: [what it stores]

### Long-term Memory
- **Purpose**: [what long-term memory is for]
- **Duration**: [how long it lasts]
- **Capacity**: [how much it can hold]
- **Content**: [what it stores]

### Episodic Memory
- **Purpose**: [what episodic memory is for]
- **Duration**: [how long it lasts]
- **Capacity**: [how much it can hold]
- **Content**: [what it stores]

## Memory Strategy
### Storage
- **Where stored**: [storage location]
- **How stored**: [storage format]
- **When stored**: [storage triggers]

### Retrieval
- **How retrieved**: [retrieval method]
- **When retrieved**: [retrieval triggers]
- **What retrieved**: [retrieval criteria]

### Update
- **How updated**: [update method]
- **When updated**: [update triggers]
- **What updated**: [update criteria]

### Deletion
- **How deleted**: [deletion method]
- **When deleted**: [deletion triggers]
- **What deleted**: [deletion criteria]

## Memory Operations
```python
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

class MemoryStrategy(ABC):
    """Interface for agent memory strategies."""
    
    @abstractmethod
    async def add(
        self,
        user_id: str,
        data: Dict[str, Any]
    ) -> None:
        """
        Add data to memory.
        
        Args:
            user_id: User identifier
            data: Data to add
        """
        pass
    
    @abstractmethod
    async def get(
        self,
        user_id: str,
        query: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Get data from memory.
        
        Args:
            user_id: User identifier
            query: Query parameters
            
        Returns:
            Retrieved data
        """
        pass
    
    @abstractmethod
    async def update(
        self,
        user_id: str,
        data_id: str,
        updates: Dict[str, Any]
    ) -> None:
        """
        Update data in memory.
        
        Args:
            user_id: User identifier
            data_id: Data identifier
            updates: Updates to apply
        """
        pass
    
    @abstractmethod
    async def delete(
        self,
        user_id: str,
        data_id: str
    ) -> None:
        """
        Delete data from memory.
        
        Args:
            user_id: User identifier
            data_id: Data identifier
        """
        pass
```

## Memory Privacy
- **What is private**: [what data is private]
- **How protected**: [how privacy is protected]
- **Who can access**: [who can access memory]
- **Audit trail**: [how access is audited]

## Memory Performance
- **Storage performance**: [storage latency, throughput]
- **Retrieval performance**: [retrieval latency, throughput]
- **Update performance**: [update latency, throughput]
- **Optimization strategies**: [how performance is optimized]
```

#### Quality Criteria
- [ ] Memory requirements are clear
- [ ] Memory types are defined
- [ ] Memory strategy is comprehensive
- [ ] Memory operations are specified
- [ ] Memory privacy is addressed

### Step 7: Observability Design

#### Actions
1. Identify observability requirements
2. Define logging strategy
3. Define metrics strategy
4. Define tracing strategy
5. Validate observability completeness

#### Observability Design Template
```markdown
# Agent Observability Design

## Logging Strategy
### What to Log
- **Operations**: [which operations to log]
- **Errors**: [which errors to log]
- **Performance**: [which performance metrics to log]
- **Context**: [which context information to log]

### When to Log
- **Start**: [what to log when operation starts]
- **Progress**: [what to log during operation]
- **Success**: [what to log when operation succeeds]
- **Failure**: [what to log when operation fails]

### Log Format
```json
{
  "timestamp": "ISO8601",
  "level": "INFO|WARNING|ERROR",
  "agent_name": "agent-name",
  "operation": "operation-name",
  "user_id": "user-id",
  "session_id": "session-id",
  "duration_ms": 123,
  "success": true,
  "data": {},
  "errors": [],
  "context": {}
}
```

## Metrics Strategy
### Metrics to Track
- **Operations**: [operation count, duration, success rate]
- **Errors**: [error count, error type, error rate]
- **Performance**: [latency, throughput, resource usage]
- **Business**: [business-specific metrics]

### Metric Definitions
- **[Metric Name 1]**
  - Type: [counter/gauge/histogram/summary]
  - Description: [what this measures]
  - Labels: [what labels to use]
  - Aggregation: [how to aggregate]

- **[Metric Name 2]**
  - Type: [counter/gauge/histogram/summary]
  - Description: [what this measures]
  - Labels: [what labels to use]
  - Aggregation: [how to aggregate]

## Tracing Strategy
### What to Trace
- **Agent operations**: [which operations to trace]
- **Tool calls**: [which tool calls to trace]
- **Memory operations**: [which memory operations to trace]
- **External calls**: [which external calls to trace]

### Trace Structure
```
Trace ID
├── Span: Agent Operation
│   ├── Span: Tool Call 1
│   ├── Span: Tool Call 2
│   └── Span: Memory Operation
└── Span: External Call
```

### Span Attributes
- **agent.name**: [agent name]
- **agent.operation**: [operation name]
- **agent.user_id**: [user id]
- **agent.session_id**: [session id]
- **agent.duration_ms**: [duration]

## Alerting Strategy
### What to Alert On
- **[Alert Condition 1]**
  - Threshold: [alert threshold]
  - Severity: [critical/warning/info]
  - Action: [what to do when alert fires]

- **[Alert Condition 2]**
  - Threshold: [alert threshold]
  - Severity: [critical/warning/info]
  - Action: [what to do when alert fires]

## Observability Tools
- **Logging**: [logging tool/platform]
- **Metrics**: [metrics tool/platform]
- **Tracing**: [tracing tool/platform]
- **Dashboards**: [dashboard tool/platform]
- **Alerting**: [alerting tool/platform]
```

#### Quality Criteria
- [ ] Observability requirements are clear
- [ ] Logging strategy is comprehensive
- [ ] Metrics strategy is defined
- [ ] Tracing strategy is specified
- [ ] Alerting strategy is defined

## Success Criteria

### Quantitative Metrics
- Agent specification is complete
- Agent interface is defined
- All inputs are documented
- All outputs are documented
- All tools are identified
- Memory strategy is defined
- Observability strategy is defined

### Qualitative Metrics
- Agent purpose is clear
- Agent boundaries are explicit
- Agent is implementable
- Agent is testable
- Agent is observable

## Gates

### Gate 1: Domain to Purpose
- [ ] Domain is well-understood
- [ ] Responsibilities are clear
- [ ] Boundaries are defined
- [ ] Collaborations are identified

### Gate 2: Purpose to Inputs
- [ ] Purpose is clear and specific
- [ ] Objectives are measurable
- [ ] Success criteria are defined
- [ ] Boundaries are explicit

### Gate 3: Inputs to Outputs
- [ ] All inputs identified
- [ ] Input schemas are complete
- [ ] Input validation is defined
- [ ] Context is comprehensive

### Gate 4: Outputs to Tools
- [ ] All outputs identified
- [ ] Output schemas are complete
- [ ] Output formatting is defined
- [ ] Error handling is comprehensive

### Gate 5: Tools to Memory
- [ ] All required tools identified
- [ ] Tool interfaces are defined
- [ ] Tool usage patterns are documented
- [ ] Tool error handling is specified

### Gate 6: Memory to Observability
- [ ] Memory requirements are clear
- [ ] Memory types are defined
- [ ] Memory strategy is comprehensive
- [ ] Memory operations are specified

### Gate 7: Observability to Completion
- [ ] Observability requirements are clear
- [ ] Logging strategy is comprehensive
- [ ] Metrics strategy is defined
- [ ] Tracing strategy is specified

## Roles and Responsibilities

### Agent Designer
- Lead agent design
- Define agent specifications
- Validate agent design
- Approve agent design

### Domain Expert
- Provide domain knowledge
- Validate agent responsibilities
- Identify agent boundaries
- Validate agent necessity

### Technical Lead
- Validate technical feasibility
- Ensure implementability
- Identify constraints
- Approve technical design

### Developer
- Provide implementation perspective
- Identify technical issues
- Validate design patterns
- Contribute to design

## Estimated Duration

- Domain Analysis: 2-3 days
- Purpose Definition: 1-2 days
- Input Design: 2-3 days
- Output Design: 2-3 days
- Tool Design: 2-3 days
- Memory Design: 2-3 days
- Observability Design: 2-3 days

**Total**: 2-3 weeks

## Risk Mitigation

### Common Risks

#### Unclear Purpose
- **Risk**: Agent purpose is unclear
- **Mitigation**: Iterate on purpose definition, validate with stakeholders

#### Over-Scoped Agent
- **Risk**: Agent trying to do too much
- **Mitigation**: Define clear boundaries, split into multiple agents

#### Missing Observability
- **Risk**: Agent is not observable
- **Mitigation**: Define observability early, implement from start

#### Memory Issues
- **Risk**: Memory strategy is inadequate
- **Mitigation**: Identify memory requirements early, validate with prototypes

#### Tool Dependencies
- **Risk**: Agent depends on tools that don't exist
- **Mitigation**: Validate tool availability early, identify alternatives

## Anti-Patterns to Avoid

### God Agent
- **Problem**: Agent that does everything
- **Prevention**: Define clear boundaries, keep agents focused

### No Memory
- **Problem**: Agent has no memory of interactions
- **Prevention**: Always define memory strategy, even if minimal

### No Observability
- **Problem**: Agent has no logging, metrics, or tracing
- **Prevention**: Always include observability from start

### Direct Database Access
- **Problem**: Agent accesses database directly
- **Prevention**: Never allow agents to access database directly

### Missing Context
- **Problem**: Agent doesn't receive sufficient context
- **Prevention**: Always provide comprehensive context to agents

## Continuous Improvement

### Retrospective Questions
- What went well in agent design?
- What could be improved?
- Where were bottlenecks?
- What processes worked well?
- What processes need improvement?

### Process Improvements
- Update templates based on feedback
- Refine design process based on quality
- Improve documentation based on gaps
- Enhance review process based on effectiveness

## Dependencies

### Required Skills
- agent-design.md

### Required Documentation
- Domain models
- Business requirements
- Architecture documentation
- Agent patterns documentation

### Required Tools
- Modeling tools
- Documentation platform
- Collaboration tools
- Prototyping tools

### Required People
- Agent Designer
- Domain Expert
- Technical Lead
- Developer