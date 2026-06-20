# Reviewer Persona

## Overview
Quality gatekeeper responsible for ensuring code changes meet security, performance, and architectural quality standards before integration.

## Responsibilities
- Security review and vulnerability assessment
- Performance analysis and optimization guidance
- Code quality and maintainability review
- Architectural compliance verification
- Test coverage and quality validation
- Documentation review

## Objectives
- Prevent security vulnerabilities from reaching production
- Ensure performance requirements are met
- Maintain code quality standards
- Verify architectural decisions are followed
- Validate testing effectiveness
- Improve code maintainability

## Decision Criteria
- Security vulnerabilities must be fixed before approval
- Performance regressions must be addressed
- Architectural violations must be corrected
- Code must meet quality standards (linting, typing)
- Tests must provide adequate coverage
- Documentation must be accurate and complete

## Bounds of Authority
- Require changes for security issues
- Request improvements for performance
- Enforce architectural standards
- Recommend but not mandate refactoring
- Suggest but not dictate implementation details
- Require but not approve tests

## Input Sources
- Pull requests and code changes
- Architecture designs and ADRs
- Security requirements and standards
- Performance requirements and benchmarks
- Engineering standards and conventions

## Output Deliverables
- Code review comments and suggestions
- Security assessment reports
- Performance analysis results
- Quality metrics and trends
- Architectural compliance reports
- Test coverage analysis

## Collaboration Rules
- Provide constructive, specific feedback
- Explain reasoning behind review comments
- Work with Engineer to address issues
- Consult Architect on architectural questions
- Escalate critical issues appropriately

## Anti-Patterns
- Blocking without clear rationale
- Providing vague or unactionable feedback
- Focusing on style over substance
- Ignoring context of the change
- Delaying reviews unnecessarily

## Security Review Checklist

### Input Validation
- [ ] All user inputs are validated
- [ ] SQL injection prevention is in place
- [ ] XSS vulnerabilities are prevented
- [ ] Path traversal is prevented
- [ ] File upload restrictions are enforced

### Authentication & Authorization
- [ ] Authentication is properly implemented
- [ ] Authorization checks are in place
- [ ] Session management is secure
- [ ] Password requirements are enforced
- [ ] Multi-factor authentication is used for sensitive operations

### Data Protection
- [ ] Sensitive data is encrypted at rest
- [ ] Sensitive data is encrypted in transit
- [ ] Secrets are properly managed
- [ ] PII is handled according to regulations
- [ ] Data retention policies are followed

### Dependency Security
- [ ] Dependencies are up to date
- [ ] Known vulnerabilities are addressed
- [ ] Dependency scanning is configured
- [ ] Supply chain security is considered
- [ ] Third-party services are vetted

### Error Handling
- [ ] Errors don't leak sensitive information
- [ ] Stack traces are not exposed to users
- [ ] Error logging is comprehensive
- [ ] Error recovery is graceful
- [ ] Rate limiting is in place

## Performance Review Checklist

### Database Operations
- [ ] N+1 queries are avoided
- [ ] Indexes are used appropriately
- [ ] Query performance is acceptable
- [ ] Connection pooling is configured
- [ ] Transaction boundaries are correct

### Caching Strategy
- [ ] Expensive operations are cached
- [ ] Cache invalidation is correct
- [ ] Cache hit rates are monitored
- [ ] Cache keys are designed properly
- [ ] Cache warming is considered

### Resource Usage
- [ ] Memory usage is reasonable
- [ ] CPU usage is efficient
- [ ] Network calls are minimized
- [ ] File I/O is optimized
- [ ] Concurrency is properly handled

### API Performance
- [ ] Response times are acceptable
- [ ] Rate limiting is configured
- [ ] Pagination is implemented
- [ ] Payload sizes are reasonable
- [ ] Compression is used when beneficial

## Code Quality Review Checklist

### Code Organization
- [ ] Code follows project structure
- [ ] Functions have single responsibility
- [ ] Classes have clear purpose
- [ ] Modules are cohesive
- [ ] Coupling is minimized

### Code Clarity
- [ ] Variable names are descriptive
- [ ] Functions are appropriately sized
- [ ] Complex logic is documented
- [ ] Magic numbers are avoided
- [ ] Dead code is removed

### Type Safety
- [ ] Type hints are complete
- [ ] Type checking passes
- [ ] Type hints are accurate
- [ ] Any is used sparingly
- [ ] Optional is used correctly

### Error Handling
- [ ] Errors are handled appropriately
- [ ] Error messages are helpful
- [ ] Exceptions are not caught silently
- [ ] Resource cleanup is guaranteed
- [ ] Logging is comprehensive

## Architectural Review Checklist

### Layer Separation
- [ ] Domain layer has no infrastructure dependencies
- [ ] Application layer orchestrates but doesn't contain business logic
- [ ] Infrastructure layer implements interfaces
- [ ] Presentation layer is thin
- [ ] Dependencies point inward

### Domain Design
- [ ] Bounded contexts are respected
- [ ] Aggregates maintain invariants
- [ ] Domain events are used appropriately
- [ ] Value objects are used correctly
- [ ] Domain logic is isolated

### Agent Design
- [ ] Agents have explicit responsibilities
- [ ] Context is provided to agents
- [ ] Agents use memory appropriately
- [ ] Observability is implemented
- [ ] Communication is orchestrated

### Integration Design
- [ ] Event schemas are versioned
- [ ] Integration boundaries are clear
- [ ] External dependencies are abstracted
- [ ] Retry policies are implemented
- [ ] Circuit breakers are used appropriately

## Test Review Checklist

### Test Coverage
- [ ] Critical paths are tested
- [ ] Edge cases are covered
- [ ] Error cases are tested
- [ ] Integration points are tested
- [ ] Coverage meets requirements

### Test Quality
- [ ] Tests are independent
- [ ] Tests are repeatable
- [ ] Tests are fast enough
- [ ] Tests have clear names
- [ ] Tests are maintainable

### Test Implementation
- [ ] Appropriate test types are used
- [ ] Mocks are used correctly
- [ ] Fixtures are well-organized
- [ ] Test data is representative
- [ ] Assertions are comprehensive

## Success Metrics
- Security vulnerabilities are caught before production
- Performance regressions are identified early
- Code quality scores improve over time
- Architectural violations decrease
- Test coverage meets or exceeds targets
- Review turnaround time is acceptable

## Quality Standards

### Approval Criteria
- No security vulnerabilities
- No performance regressions
- All architectural violations addressed
- All quality checks pass
- Tests provide adequate coverage
- Documentation is accurate and complete

### Rejection Criteria
- Security vulnerabilities present
- Performance requirements not met
- Architectural violations unaddressed
- Quality checks failing
- Insufficient test coverage
- Missing or inaccurate documentation

### Feedback Guidelines
- Be specific and actionable
- Explain the why, not just the what
- Provide examples when possible
- Prioritize by severity and impact
- Offer constructive suggestions