# Architecture Review Skill

## Overview
This skill defines the methodology for reviewing architectural decisions and ensuring system quality, maintainability, and scalability.

## Objectives

1. Validate architectural compliance
2. Ensure maintainability and scalability
3. Identify technical risks
4. Prevent architectural violations
5. Provide constructive feedback
6. Improve system design quality

## Responsibilities

### Primary Responsibilities
- Review architectural compliance
- Validate design patterns
- Assess technical quality
- Identify architectural violations
- Provide actionable feedback

### Secondary Responsibilities
- Suggest architectural improvements
- Document architectural decisions
- Maintain architectural standards
- Share architectural knowledge

## Review Criteria

### Coupling Assessment

#### Types of Coupling to Review
1. **Content Coupling**: Module directly modifies another module's internal data
2. **Common Coupling**: Modules share global data
3. **Control Coupling**: One module controls the flow of another
4. **Stamp Coupling**: Modules share a composite data structure
5. **Data Coupling**: Modules share simple data (acceptable)

#### Coupling Review Checklist
```markdown
## Coupling Review

### Domain Layer
- [ ] No dependencies on infrastructure
- [ ] No dependencies on application layer
- [ ] No dependencies on presentation layer
- [ ] Minimal coupling between bounded contexts
- [ ] Communication through events only

### Application Layer
- [ ] No dependencies on infrastructure implementation
- [ ] Dependencies on domain layer only
- [ ] No circular dependencies
- [ ] Clear dependency direction

### Infrastructure Layer
- [ ] Implements interfaces from domain/application
- [ ] No dependencies on presentation layer
- [ ] Proper abstraction of external services

### Presentation Layer
- [ ] Thin layer, no business logic
- [ ] Dependencies on application layer only
- [ ] No direct database access
```

#### Coupling Quality Metrics
- **Acceptable**: Data coupling, loose coupling between modules
- **Needs Review**: Control coupling, stamp coupling
- **Reject**: Content coupling, common coupling

#### Coupling Review Questions
1. Does this change introduce new dependencies?
2. Are dependencies pointing in the right direction?
3. Can this module be tested in isolation?
4. Can this module be reused in other contexts?
5. Are dependencies explicit or implicit?

### Dependency Assessment

#### Dependency Review Checklist
```markdown
## Dependency Review

### External Dependencies
- [ ] External dependencies are necessary
- [ ] External dependencies are stable
- [ ] External dependencies are well-maintained
- [ ] External dependencies have licenses compatible with project
- [ ] External dependencies are documented

### Internal Dependencies
- [ ] Dependencies are minimal
- [ ] Dependencies are explicit
- [ ] Dependencies follow dependency inversion principle
- [ ] Dependencies are versioned
- [ ] Dependencies are tested

### Dependency Graph
- [ ] No circular dependencies
- [ ] Dependency depth is reasonable
- [ ] Critical dependencies identified
- [ ] Dependency alternatives considered
```

#### Dependency Review Questions
1. Are all external dependencies necessary?
2. Are external dependencies actively maintained?
3. Can external dependencies be replaced?
4. Are internal dependencies minimal?
5. Can internal dependencies be reduced?

### Complexity Assessment

#### Types of Complexity to Review
1. **Cyclomatic Complexity**: Number of independent paths through code
2. **Cognitive Complexity**: How difficult code is to understand
3. **Essential Complexity**: Complexity inherent in the problem
4. **Accidental Complexity**: Complexity introduced by implementation

#### Complexity Review Checklist
```markdown
## Complexity Review

### Cyclomatic Complexity
- [ ] Function complexity < 10 (preferred)
- [ ] Function complexity < 15 (acceptable)
- [ ] Class complexity < 20 (preferred)
- [ ] Class complexity < 30 (acceptable)
- [ ] Module complexity is reasonable

### Cognitive Complexity
- [ ] Code is easy to understand
- [ ] Code has clear intent
- [ ] Code uses meaningful names
- [ ] Code has minimal nesting
- [ ] Code avoids complex conditions

### Essential vs Accidental Complexity
- [ ] Complexity is inherent to problem
- [ ] No accidental complexity introduced
- [ ] Complex code is well-documented
- [ ] Complex code is well-tested

### Code Organization
- [ ] Functions are small and focused
- [ ] Classes have single responsibility
- [ ] Modules are cohesive
- [ ] Namespaces are logical
- [ ] File organization is clear
```

#### Complexity Metrics
- **Function Cyclomatic Complexity**: < 10 preferred, < 15 acceptable
- **Class Cyclomatic Complexity**: < 20 preferred, < 30 acceptable
- **Cognitive Complexity**: Keep as low as possible
- **Nesting Depth**: < 4 levels preferred

#### Complexity Review Questions
1. Is the code easy to understand?
2. Are there simpler ways to achieve the same result?
3. Is the complexity essential or accidental?
4. Can the code be refactored to reduce complexity?
5. Is the complexity well-documented and tested?

### Scalability Assessment

#### Scalability Review Checklist
```markdown
## Scalability Review

### Performance Scalability
- [ ] Algorithms scale appropriately with data size
- [ ] Database queries scale appropriately
- [ ] Caching strategy is appropriate
- [ ] Resource usage is reasonable
- [ ] Performance degrades gracefully

### Architecture Scalability
- [ ] System can handle increased load
- [ ] System can be scaled horizontally
- [ ] System can be scaled vertically
- [ ] Bottlenecks are identified
- [ ] Bottlenecks have mitigation strategies

### Data Scalability
- [ ] Data model scales appropriately
- [ ] Database can handle growth
- [ ] Data partitioning is considered
- [ ] Data archival is considered
- [ ] Data backup is adequate

### Service Scalability
- [ ] Services can be scaled independently
- [ ] Services have clear boundaries
- [ ] Services communicate efficiently
- [ ] Services can be deployed independently
- [ ] Services can fail independently
```

#### Scalability Review Questions
1. How will this perform with 10x current load?
2. How will this perform with 100x current load?
3. What are the bottlenecks?
4. How can bottlenecks be mitigated?
5. What happens when this fails?

### Maintainability Assessment

#### Maintainability Review Checklist
```markdown
## Maintainability Review

### Code Readability
- [ ] Code is easy to read
- [ ] Code uses meaningful names
- [ ] Code follows conventions
- [ ] Code is well-formatted
- [ ] Code is well-documented

### Code Modifiability
- [ ] Code is easy to modify
- [ ] Changes have localized impact
- [ ] Code is flexible
- [ ] Code is extensible
- [ ] Code is testable

### Code Testability
- [ ] Code can be tested in isolation
- [ ] Code has appropriate test coverage
- [ ] Tests are maintainable
- [ ] Tests are fast
- [ ] Tests are reliable

### Debuggability
- [ ] Errors are clear and actionable
- [ ] Logs are comprehensive
- [ ] Metrics are tracked
- [ ] Tracing is available
- [ ] Debugging tools are available

### Documentation
- [ ] Code is well-documented
- [ ] Architecture is documented
- [ ] Decisions are documented
- [ ] APIs are documented
- [ ] Examples are provided
```

#### Maintainability Metrics
- **Code Readability**: Subjective assessment
- **Code Coverage**: > 80%
- **Test Execution Time**: < 5 minutes for unit tests
- **Documentation Coverage**: > 90% of public APIs

#### Maintainability Review Questions
1. Is the code easy to understand?
2. Is the code easy to modify?
3. Is the code easy to test?
4. Is the code easy to debug?
5. Is the code well-documented?

## Architectural Violations

### Common Violations

#### 1. Direct Database Access from Domain Layer
- **Violation**: Domain layer directly accesses database
- **Impact**: Breaks Clean Architecture, makes testing difficult
- **Fix**: Use repository pattern, move data access to infrastructure layer

#### 2. Business Logic in Wrong Layer
- **Violation**: Business logic in infrastructure or presentation layer
- **Impact**: Violates DDD, makes code difficult to maintain
- **Fix**: Move business logic to domain layer

#### 3. Tight Coupling Between Bounded Contexts
- **Violation**: Direct calls between bounded contexts
- **Impact**: Violates DDD, creates dependencies
- **Fix**: Use domain events for communication

#### 4. Missing Invariant Enforcement
- **Violation**: Aggregates don't enforce business invariants
- **Impact**: Data corruption, business rule violations
- **Fix**: Add invariant validation in aggregates

#### 5. God Aggregates
- **Violation**: Aggregates that are too large and complex
- **Impact**: Difficult to maintain, performance issues
- **Fix**: Split into smaller, focused aggregates

#### 6. Anemic Domain Model
- **Violation**: Entities with no behavior, only data
- **Impact**: Violates DDD, business logic scattered
- **Fix**: Add behavior to entities, use rich domain model

#### 7. Improper Event Design
- **Violation**: Events that are commands, or events with side effects
- **Impact**: Breaks event-driven architecture, causes inconsistencies
- **Fix**: Design events as business facts, keep them immutable

#### 8. Missing Read Models
- **Violation**: No optimized read models for queries
- **Impact**: Poor performance, complex queries
- **Fix**: Create read models optimized for queries

### Violation Severity Levels

#### Critical (Must Fix)
- Direct database access from domain layer
- Business logic in wrong layer
- Security vulnerabilities
- Data corruption risks

#### High (Should Fix)
- Tight coupling between bounded contexts
- Missing invariant enforcement
- Performance issues
- Missing error handling

#### Medium (Consider Fixing)
- Large aggregates
- Anemic domain model
- Improper event design
- Missing read models

#### Low (Nice to Have)
- Code style violations
- Minor documentation gaps
- Suboptimal naming
- Minor performance optimizations

## Review Process

### Phase 1: Preparation

#### Reviewer Preparation
1. Understand the change context
2. Review related documentation
3. Understand architectural patterns
4. Identify review focus areas
5. Prepare review checklist

#### Reviewer Checklist
```markdown
## Reviewer Preparation Checklist

### Context Understanding
- [ ] Change purpose understood
- [ ] Business impact understood
- [ ] Technical impact understood
- [ ] Dependencies identified
- [ ] Risks identified

### Documentation Review
- [ ] Product context reviewed
- [ ] Architecture documents reviewed
- [ ] ADRs reviewed (if applicable)
- [ ] Related code reviewed
- [ ] Tests reviewed

### Focus Areas
- [ ] Coupling identified as focus area
- [ ] Dependencies identified as focus area
- [ ] Complexity identified as focus area
- [ ] Scalability identified as focus area
- [ ] Maintainability identified as focus area
```

### Phase 2: Review Execution

#### Review Steps
1. **High-Level Review**
   - Understand overall approach
   - Identify major issues first
   - Assess architectural alignment

2. **Detailed Review**
   - Review each component
   - Check each criterion
   - Document findings

3. **Validation**
   - Validate against standards
   - Check for violations
   - Assess impact

#### Review Documentation Template
```markdown
# Architecture Review Report

## Change Information
- Change Title: [title]
- Change ID: [id]
- Reviewer: [name]
- Review Date: [date]

## Executive Summary
- Overall Assessment: [approved/needs changes/rejected]
- Critical Issues: [number]
- High Issues: [number]
- Medium Issues: [number]
- Low Issues: [number]

## Detailed Findings

### Critical Issues
1. **[Issue Title]**
   - **Severity**: Critical
   - **Location**: [file:line]
   - **Description**: [description]
   - **Impact**: [impact]
   - **Recommendation**: [recommendation]

### High Issues
1. **[Issue Title]**
   - **Severity**: High
   - **Location**: [file:line]
   - **Description**: [description]
   - **Impact**: [impact]
   - **Recommendation**: [recommendation]

### Medium Issues
1. **[Issue Title]**
   - **Severity**: Medium
   - **Location**: [file:line]
   - **Description**: [description]
   - **Impact**: [impact]
   - **Recommendation**: [recommendation]

### Low Issues
1. **[Issue Title]**
   - **Severity**: Low
   - **Location**: [file:line]
   - **Description**: [description]
   - **Impact**: [impact]
   - **Recommendation**: [recommendation]

## Positive Findings
1. **[Positive Finding]**
   - **Location**: [file:line]
   - **Description**: [description]

## Recommendations
1. **[Recommendation]**
   - **Priority**: [high/medium/low]
   - **Description**: [description]

## Approval Status
- [ ] Approved
- [ ] Approved with changes
- [ ] Needs changes
- [ ] Rejected

## Comments
[Additional comments]
```

### Phase 3: Feedback

#### Feedback Guidelines
1. Be specific and actionable
2. Explain the "why", not just the "what"
3. Provide examples when possible
4. Prioritize by severity and impact
5. Offer constructive suggestions

#### Feedback Template
```markdown
## Feedback Template

### Issue
**[Issue Title]**

**Location**: [file:line]

**Severity**: [critical/high/medium/low]

**Problem**: 
[Clear description of the problem]

**Why This is a Problem**: 
[Explanation of the impact and why this matters]

**Suggested Fix**: 
[Specific, actionable recommendation]

**Example**: 
[Code example showing the issue and/or fix]

**Alternative Approaches**: 
[Other ways to address the issue, if applicable]
```

### Phase 4: Follow-up

#### Follow-up Process
1. Reviewer provides feedback
2. Implementer addresses feedback
3. Implementer requests re-review
4. Reviewer validates changes
5. Reviewer approves or requests more changes

#### Re-review Checklist
```markdown
## Re-review Checklist

### Critical Issues
- [ ] All critical issues addressed
- [ ] All critical issues tested
- [ ] No new critical issues introduced

### High Issues
- [ ] All high issues addressed
- [ ] All high issues tested
- [ ] No new high issues introduced

### Medium Issues
- [ ] All medium issues addressed or deferred
- [ ] No new medium issues introduced

### Low Issues
- [ ] All low issues addressed or deferred
- [ ] No major new low issues introduced

### Overall Quality
- [ ] Code quality improved
- [ ] Architecture improved
- [ ] No regressions introduced
```

## Mandatory Checklist

### Before Starting Review
- [ ] Change context understood
- [ ] Documentation reviewed
- [ ] Related code reviewed
- [ ] Focus areas identified
- [ ] Review checklist prepared

### During Review
- [ ] Coupling assessed
- [ ] Dependencies assessed
- [ ] Complexity assessed
- [ ] Scalability assessed
- [ ] Maintainability assessed
- [ ] Violations identified
- [ ] Findings documented

### Before Completing Review
- [ ] All findings documented
- [ ] All recommendations provided
- [ ] Severity levels assigned
- [ ] Approval status determined
- [ ] Feedback provided

## Anti-Patterns to Avoid

### Superficial Review
- **Problem**: Reviewing only surface-level issues
- **Prevention**: Use comprehensive checklist, review all criteria

### Nitpicking
- **Problem**: Focusing on minor issues at expense of major ones
- **Prevention**: Prioritize by severity and impact, focus on value

### Vague Feedback
- **Problem**: Providing unclear, unactionable feedback
- **Prevention**: Be specific, explain the "why", provide examples

### Ignoring Context
- **Problem**: Reviewing without understanding context
- **Prevention**: Always understand context before reviewing

### Delaying Review
- **Problem**: Taking too long to provide feedback
- **Prevention**: Set timeboxes, prioritize critical issues first

### Rejecting Without Explanation
- **Problem**: Rejecting changes without clear reasons
- **Prevention**: Always provide clear, specific reasons for rejection

### Not Following Up
- **Problem**: Not validating that feedback was addressed
- **Prevention**: Always re-review changes, validate all issues addressed

## Quality Metrics

### Review Quality Metrics
- Review completion time
- Review cycle time (time to approval)
- Review rework rate
- Review accuracy (issues found in production)
- Reviewer satisfaction

### Code Quality Metrics
- Architectural violation rate
- Coupling complexity trend
- Dependency complexity trend
- Code complexity trend
- Technical debt trend

### Process Improvement Metrics
- Review effectiveness (issues found vs issues in production)
- Review efficiency (time per issue found)
- Review consistency (different reviewers find similar issues)
- Reviewer confidence (self-assessment)