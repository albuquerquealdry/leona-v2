# Sprint Execution Skill

## Overview
This skill defines the methodology for executing tasks within sprints, ensuring consistent, high-quality delivery following all project standards.

## Objectives

1. Execute tasks according to defined workflows
2. Maintain architectural and engineering standards
3. Ensure all quality gates are passed
4. Update documentation as changes are made
5. Validate all work before marking as done
6. Enable agents to work with minimal additional instructions

## Responsibilities

### Primary Responsibilities
- Execute tasks according to workflows
- Follow all engineering standards
- Maintain architectural compliance
- Update documentation
- Ensure quality standards are met

### Secondary Responsibilities
- Identify and communicate blockers
- Suggest process improvements
- Maintain task documentation
- Share knowledge with team

## Task Execution Process

### Phase 1: Task Initialization (WIP)

#### Entry Criteria for WIP
- Task is in "Ready" state
- Task has clear acceptance criteria
- Task has been assigned
- Dependencies are resolved
- Team has capacity

#### Task WIP Checklist
```markdown
## Task WIP Checklist

### Before Starting Work
- [ ] Task moved to WIP status
- [ ] Acceptance criteria reviewed
- [ ] Dependencies confirmed resolved
- [ ] Technical approach understood
- [ ] Required skills identified

### Knowledge Gathering
- [ ] Read relevant steering documents
- [ ] Read product context
- [ ] Read relevant skills
- [ ] Read dependencies documentation
- [ ] Review existing code
```

#### Step 1: Read Steering Documents
```bash
# Priority order
1. .kilo/steering/product-vision.md
2. .kilo/steering/architecture.md
3. .kilo/steering/engineering-standards.md
4. .kilo/steering/agent-design.md
```

#### Step 2: Read Product Context
```bash
# Product context location
.kilo/memory/product/

# Review order
1. Product vision and goals
2. User personas
3. Feature specifications
4. User journeys
```

#### Step 3: Read Relevant Skills
```bash
# Skills location
.kilo/skills/

# Select based on task type
- product-discovery.md
- domain-modeling.md
- event-storming.md
- data-architecture.md
- agent-design.md
- backend-development.md
- frontend-development.md
- architecture-review.md
```

#### Step 4: Read Dependencies
```bash
# Dependencies to review
- Existing code in affected modules
- Related domain models
- Event contracts
- API contracts
- Database schemas
- Testing patterns
```

#### Step 5: Create Execution Plan
```markdown
## Task Execution Plan

### Task Information
- Task ID: [task-id]
- Task Title: [task-title]
- Task Type: [feature/bug/refactor/test/doc]
- Priority: [high/medium/low]
- Story Points: [points]

### Acceptance Criteria
1. [AC1]
2. [AC2]
3. [AC3]

### Implementation Approach
1. [Step 1]
   - [Sub-step 1.1]
   - [Sub-step 1.2]
   - [Output]: [what will be produced]
   
2. [Step 2]
   - [Sub-step 2.1]
   - [Sub-step 2.2]
   - [Output]: [what will be produced]

### Technical Considerations
- [Consideration 1]
- [Consideration 2]
- [Consideration 3]

### Dependencies
- [Dependency 1]
- [Dependency 2]

### Risks
- [Risk 1]: [mitigation]
- [Risk 2]: [mitigation]

### Testing Strategy
- Unit tests: [what to test]
- Integration tests: [what to test]
- E2E tests: [what to test]

### Success Criteria
- [Criteria 1]
- [Criteria 2]
- [Criteria 3]
```

### Phase 2: Task Execution

#### Step 6: Execute Implementation
```bash
# Follow implementation workflow based on task type

# For backend tasks:
.kilo/workflows/backend-implementation.md

# For frontend tasks:
.kilo/workflows/frontend-implementation.md

# For domain design:
.kilo/workflows/domain-design.md

# For agent design:
.kilo/workflows/agent-design.md
```

#### Step 7: Update Documentation
```markdown
## Documentation Updates

### Code Documentation
- [ ] All new code has docstrings
- [ ] All public methods have examples
- [ ] Complex logic has comments
- [ ] Type hints are complete

### Architecture Documentation
- [ ] ADRs created for significant decisions
- [ ] Domain models updated
- [ ] Event schemas updated
- [ ] API documentation updated

### Process Documentation
- [ ] Tasks updated with implementation notes
- [ ] Blockers documented
- [ ] Decisions documented
- [ ] Lessons learned captured
```

### Phase 3: Task Validation

#### Step 8: Validate Implementation
```markdown
## Validation Checklist

### Code Quality
- [ ] Code passes linting (ruff)
- [ ] Code passes type checking (mypy)
- [ ] Code passes security scanning (bandit)
- [ ] Code follows project conventions
- [ ] Code is well-structured

### Testing
- [ ] Unit tests written and passing
- [ ] Integration tests written and passing
- [ ] E2E tests written and passing
- [ ] Test coverage meets requirements (> 80%)
- [ ] Tests are independent and repeatable

### Functionality
- [ ] All acceptance criteria met
- [ ] User stories work as expected
- [ ] Edge cases handled
- [ ] Error cases handled
- [ ] Performance requirements met

### Architecture
- [ ] Follows DDD principles
- [ ] Follows Clean Architecture
- [ ] Follows Event-Driven Architecture
- [ ] Follows Agent-Oriented Design
- [ ] No architectural violations

### Security
- [ ] Input validation implemented
- [ ] Output sanitization implemented
- [ ] No security vulnerabilities
- [ ] Secrets properly managed
- [ ] Authentication/authorization correct

### Documentation
- [ ] Code documentation complete
- [ ] Architecture documentation updated
- [ ] API documentation updated
- [ ] Process documentation updated
- [ ] Change log updated
```

#### Step 9: Self-Review
```markdown
## Self-Review Questions

### Code Quality
1. Is the code easy to understand?
2. Is the code well-organized?
3. Is the code properly tested?
4. Is the code properly documented?
5. Are there any code smells?

### Architecture
1. Does the code follow architectural patterns?
2. Are dependencies appropriate?
3. Is coupling minimized?
4. Is cohesion maximized?
5. Are invariants maintained?

### Functionality
1. Does the implementation meet requirements?
2. Are edge cases handled?
3. Are error cases handled?
4. Is performance acceptable?
5. Is user experience good?

### Testing
1. Are tests comprehensive?
2. Are tests maintainable?
3. Are tests fast enough?
4. Are tests independent?
5. Do tests provide confidence?

### Security
1. Is input validated?
2. Is output sanitized?
3. Are secrets protected?
4. Is access controlled?
5. Are errors handled securely?
```

### Phase 4: Task Completion

#### Step 10: Prepare for Review
```markdown
## Review Preparation

### Review Checklist
- [ ] All code committed
- [ ] All tests passing
- [ ] All quality checks passing
- [ ] Documentation updated
- [ ] Change log updated

### Review Package
1. **Pull Request Description**
   - Purpose of changes
   - Summary of changes
   - Testing performed
   - Screenshots/UI changes (if applicable)
   - Breaking changes (if any)

2. **Code Changes**
   - All modified files
   - All new files
   - All deleted files

3. **Documentation Changes**
   - Updated documentation
   - New documentation
   - ADRs (if applicable)

4. **Test Results**
   - Test coverage report
   - Test execution results
   - Performance metrics (if applicable)
```

### Phase 5: Review Response

#### Step 11: Address Review Feedback
```markdown
## Review Response Checklist

### Feedback Processing
- [ ] All review comments acknowledged
- [ ] All required changes implemented
- [ ] All suggestions considered
- [ ] All questions answered
- [ ] All clarifications provided

### Validation After Changes
- [ ] All tests still passing
- [ ] All quality checks still passing
- [ ] All changes properly tested
- [ ] All documentation updated
- [ ] All review requirements met
```

## Criteria for Task States

### Ready State

#### Entry Criteria
- [ ] Task is defined with clear acceptance criteria
- [ ] Task is estimated and prioritized
- [ ] Task is broken down into actionable items
- [ ] Dependencies are identified
- [ ] Technical approach is understood

#### Exit Criteria
- [ ] Task moved to WIP
- [ ] Task is assigned
- [ ] Team has capacity

### WIP State

#### Entry Criteria
- [ ] Task is in Ready state
- [ ] Task is assigned
- [ ] Team has capacity
- [ ] Dependencies are resolved

#### Exit Criteria
- [ ] All acceptance criteria met
- [ ] All tests passing
- [ ] All quality checks passing
- [ ] Documentation updated
- [ ] Ready for review

### Review State

#### Entry Criteria
- [ ] Task moved from WIP
- [ ] Pull request created
- [ ] Review package prepared
- [ ] All tests passing

#### Exit Criteria
- [ ] All review feedback addressed
- [ ] All required changes implemented
- [ ] All tests still passing
- [ ] Approved for merge

### Done State

#### Entry Criteria
- [ ] Task is in Review state
- [ ] Pull request approved
- [ ] All review feedback addressed
- [ ] All tests passing

#### Exit Criteria
- [ ] Task is closed
- [ ] Metrics collected
- [ ] Lessons learned captured
- [ ] Knowledge shared

## Definition of Done

### Code Quality
- [ ] Code passes all linting rules
- [ ] Code passes all type checking
- [ ] Code passes all security scanning
- [ ] Code follows project conventions
- [ ] Code has no technical debt introduced

### Testing
- [ ] Unit tests written and passing
- [ ] Integration tests written and passing
- [ ] E2E tests written and passing
- [ ] Test coverage >= 80%
- [ ] All tests are independent and repeatable

### Documentation
- [ ] All public APIs documented
- [ ] All complex logic documented
- [ ] All architectural decisions documented (if applicable)
- [ ] All user-facing changes documented
- [ ] All process updates documented

### Architecture
- [ ] Follows DDD principles
- [ ] Follows Clean Architecture
- [ ] Follows Event-Driven Architecture
- [ ] Follows Agent-Oriented Design
- [ ] No architectural violations

### Security
- [ ] Input validation implemented
- [ ] Output sanitization implemented
- [ ] No security vulnerabilities
- [ ] Secrets properly managed
- [ ] Access control implemented

### Performance
- [ ] Performance requirements met
- [ ] No performance regressions
- [ ] Resource usage acceptable
- [ ] Database queries optimized
- [ ] Caching appropriate

### Operations
- [ ] Logs are comprehensive
- [ ] Metrics are tracked
- [ ] Errors are handled gracefully
- [ ] Monitoring is in place
- [ ] Alerts are configured (if needed)

## Mandatory Checklist

### Before Starting Task
- [ ] Task is in Ready state
- [ ] Acceptance criteria are clear
- [ ] Dependencies are resolved
- [ ] Team has capacity
- [ ] Required skills are available

### During Task Execution
- [ ] Steering documents read
- [ ] Product context understood
- [ ] Relevant skills reviewed
- [ ] Dependencies documented
- [ ] Execution plan created
- [ ] Implementation follows workflows
- [ ] Documentation updated

### Before Marking for Review
- [ ] All acceptance criteria met
- [ ] All tests passing
- [ ] All quality checks passing
- [ ] Documentation complete
- [ ] Self-review completed

### Before Marking Done
- [ ] All review feedback addressed
- [ ] All changes tested
- [ ] All documentation final
- [ ] All metrics collected
- [ ] Lessons learned captured

## Anti-Patterns to Avoid

### Skipping Preparation
- **Problem**: Starting work without understanding context
- **Prevention**: Always follow WIP checklist, read all relevant documentation

### Ignoring Standards
- **Problem**: Not following engineering or architectural standards
- **Prevention**: Always reference steering documents and skills during implementation

### Incomplete Testing
- **Problem**: Not writing comprehensive tests
- **Prevention**: Follow testing strategy, achieve required coverage

### Missing Documentation
- **Problem**: Not updating documentation
- **Prevention**: Update documentation as part of implementation, not as an afterthought

### Skipping Self-Review
- **Problem**: Not reviewing own work before submission
- **Prevention**: Always complete self-review checklist before marking for review

### Ignoring Review Feedback
- **Problem**: Not properly addressing review comments
- **Prevention**: Acknowledge all feedback, implement all required changes

### Rushing to Done
- **Problem**: Marking task as done before ready
- **Prevention**: Ensure all Definition of Done criteria are met

### Missing Knowledge Sharing
- **Problem**: Not sharing lessons learned
- **Prevention**: Always capture and share lessons learned after task completion

## Quality Gates

### Automated Quality Gates
- [ ] Code compiles without errors
- [ ] Code passes linting
- [ ] Code passes type checking
- [ ] Code passes security scanning
- [ ] All tests pass
- [ ] Test coverage >= 80%

### Manual Quality Gates
- [ ] Code review approved
- [ ] Architecture review approved (if needed)
- [ ] Security review approved (if needed)
- [ ] Performance review approved (if needed)
- [ ] Documentation review approved

## Task Execution Template

```markdown
# Task Execution Report

## Task Information
- Task ID: [task-id]
- Task Title: [task-title]
- Assigned To: [assignee]
- Started: [date]
- Completed: [date]
- Duration: [hours]

## Execution Summary
[Brief summary of what was done]

## Implementation Approach
1. [Step 1]
2. [Step 2]
3. [Step 3]

## Changes Made
### Files Modified
- [file1]: [description]
- [file2]: [description]

### Files Created
- [file1]: [description]
- [file2]: [description]

### Files Deleted
- [file1]: [reason]

## Testing Performed
- Unit tests: [number] tests, [result]
- Integration tests: [number] tests, [result]
- E2E tests: [number] tests, [result]
- Test coverage: [percentage]%

## Quality Checks
- Linting: [result]
- Type checking: [result]
- Security scanning: [result]

## Documentation Updated
- [documentation1]: [description]
- [documentation2]: [description]

## Challenges Faced
1. [Challenge 1]: [how resolved]
2. [Challenge 2]: [how resolved]

## Lessons Learned
1. [Lesson 1]
2. [Lesson 2]

## Recommendations
1. [Recommendation 1]
2. [Recommendation 2]

## Next Steps
1. [Next step 1]
2. [Next step 2]
```

## Metrics to Track

### Execution Metrics
- Task completion time
- Task accuracy (rework required)
- Code review cycle time
- Test execution time
- Quality check pass rate

### Quality Metrics
- Defect density
- Test coverage percentage
- Code review comments count
- Technical debt introduced
- Security vulnerabilities found

### Productivity Metrics
- Tasks completed per sprint
- Story points completed per sprint
- Velocity consistency
- Blocker frequency
- Dependencies resolved

## Continuous Improvement

### Sprint Retrospective Questions
1. What went well in task execution?
2. What could be improved in task execution?
3. What blockers were encountered?
4. What processes worked well?
5. What processes need improvement?

### Process Improvements
- Update workflows based on lessons learned
- Refine checklists based on feedback
- Improve documentation based on gaps
- Enhance tools based on needs
- Optimize quality gates based on results