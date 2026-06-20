# Refinement Workflow

## Overview
Structured workflow for refining backlog items, ensuring they are well-defined, properly estimated, and ready for implementation.

## Inputs
- Product backlog items
- User stories and requirements
- Technical constraints
- Architectural considerations
- Previous sprint feedback
- Stakeholder questions

## Participants
- Product Owner (provides requirements and answers questions)
- Planner (facilitates refinement and breakdown)
- Architect (provides technical guidance)
- Engineer Team (asks questions and provides estimates)
- Reviewer (identifies quality considerations)

## Process

### Phase 1: Item Selection

#### Planner Responsibilities
1. Review backlog for upcoming items
2. Prioritize items based on sprint needs
3. Identify items needing refinement
4. Schedule refinement sessions
5. Prepare background information

**Selection Criteria**:
- Items approaching top of backlog
- Items with unclear requirements
- Items with technical complexity
- Items flagged by team
- New items from stakeholders

### Phase 2: Refinement Session (30-60 minutes per item)

#### Step 1: Requirements Review (10-15 minutes)
- Product Owner explains the item
- Team asks clarifying questions
- Planner ensures understanding
- Architect identifies technical implications
- User journey is discussed

**Key Questions**:
- What problem are we solving?
- Who is the user?
- What is the expected outcome?
- What are the success criteria?
- Are there edge cases to consider?

#### Step 2: Acceptance Criteria Definition (10-15 minutes)
- Product Owner defines acceptance criteria
- Team validates criteria are testable
- Planner ensures criteria are complete
- Reviewer identifies quality implications
- Architect considers technical constraints

**Acceptance Criteria Format**:
```
Given [context]
When [action is taken]
Then [expected outcome]
And [additional outcome]
```

#### Step 3: Technical Analysis (10-15 minutes)
- Architect analyzes technical approach
- Team identifies technical challenges
- Planner notes dependencies
- Engineer Team considers implementation
- Reviewer identifies testing needs

**Technical Considerations**:
- Database schema changes required
- API modifications needed
- Performance implications
- Security considerations
- Integration points affected

#### Step 4: Task Breakdown (10-15 minutes)
- Planner breaks item into tasks
- Team validates task independence
- Architect ensures architectural compliance
- Engineer Team estimates task effort
- Reviewer includes quality tasks

**Breakdown Guidelines**:
- Each task completable in 2-4 hours
- Tasks are independent where possible
- Tasks have clear deliverables
- Testing tasks are included
- Documentation tasks are included

### Phase 3: Estimation

#### Estimation Process
1. Team uses Planning Poker for estimates
2. Each task estimated in story points
3. Architect considers technical complexity
4. Planner aggregates estimates
5. Reviewer includes quality effort

**Story Point Scale**:
- 1: Trivial, well-understood
- 2: Simple, low complexity
- 3: Moderate complexity
- 5: Complex, some unknowns
- 8: Very complex, many unknowns
- 13: Extremely complex, high risk

**Estimation Factors**:
- Complexity of implementation
- Amount of work required
- Technical uncertainty
- Risk and dependencies
- Testing and documentation effort

#### Estimation Best Practices
- Use relative sizing, not absolute time
- Consider all aspects of the work
- Include testing and documentation
- Account for technical debt
- Buffer for unknowns

### Phase 4: Risk Assessment

#### Risk Identification
- Planner identifies project risks
- Architect identifies technical risks
- Engineer Team identifies implementation risks
- Product Owner identifies scope risks
- Team collectively assesses impact

**Risk Categories**:
- Technical: Unknown technical challenges
- Scope: Requirements may change
- Dependencies: External dependencies may fail
- Resource: Key personnel may be unavailable
- Quality: Complex testing requirements

**Risk Documentation**:
- Risk description
- Impact severity (Low/Medium/High)
- Probability (Low/Medium/High)
- Mitigation strategy
- Owner and timeline

### Phase 5: Readiness Assessment

#### Definition of Ready Checklist
- [ ] User story has clear acceptance criteria
- [ ] Tasks are broken down (2-4 hours each)
- [ ] Estimates are provided for all tasks
- [ ] Dependencies are identified
- [ ] Technical approach is understood
- [ ] Testing strategy is defined
- [ ] Risks are documented
- [ ] Team has capacity to implement
- [ ] Product Owner has prioritized
- [ ] No outstanding questions

#### Ready for Development
When item meets Definition of Ready:
1. Planner updates backlog status
2. Product Owner confirms priority
3. Architect validates technical approach
4. Team estimates final effort
5. Item moves to sprint planning

## Success Criteria

### Quantitative Metrics
- 90% of refined items pass Definition of Ready
- Estimates are within 20% of actual effort
- No significant requirements changes during sprint
- Team understands all refined items
- Dependencies are accurately identified

### Qualitative Metrics
- Team has confidence in estimates
- Technical approach is clear
- Acceptance criteria are testable
- Quality considerations are addressed
- Risks are documented and understood

## Outputs

### Refined Backlog Item
Documented item including:
- User story with acceptance criteria
- Task breakdown with estimates
- Technical approach
- Dependencies
- Risks and mitigations
- Testing strategy

### Updated Backlog
Backlog with:
- Refined items marked as ready
- Prioritized items for next sprint
- Items needing further refinement
- Dependencies between items

### Risk Register
Updated risk register with:
- New risks identified
- Risk impact assessments
- Mitigation strategies
- Owners and timelines

## Anti-Patterns to Avoid

### Inadequate Breakdown
- **Problem**: Tasks that are too large or unclear
- **Prevention**: Break down until tasks are 2-4 hours

### Missing Acceptance Criteria
- **Problem**: No clear definition of done
- **Prevention**: Always define testable acceptance criteria

### Ignoring Technical Debt
- **Problem**: Not accounting for technical debt in estimates
- **Prevention**: Include refactoring tasks when needed

### Unrealistic Estimates
- **Problem**: Estimates that don't account for complexity
- **Prevention**: Use team estimation, consider technical factors

### Skipping Quality
- **Problem**: Not including time for testing and review
- **Prevention**: Always include quality tasks in breakdown

### Overlooking Dependencies
- **Problem**: Not identifying dependencies between items
- **Prevention**: Planner should explicitly map dependencies

### Rushing Refinement
- **Problem**: Spending insufficient time on refinement
- **Prevention**: Allocate adequate time, don't skip steps

## Continuous Improvement

### Retrospective Questions
- Which refinement sessions were most effective?
- Where did estimates deviate from reality?
- What questions should have been asked earlier?
- How can we improve technical understanding?
- What blockers could have been prevented?

### Process Improvements
- Update Definition of Ready based on experience
- Refine estimation techniques
- Improve technical analysis
- Enhance risk identification
- Streamline documentation

## Template

### Refinement Session Agenda

#### Item Overview (5 minutes)
- Product Owner explains item
- Context and background
- User stories and scenarios

#### Requirements Discussion (15 minutes)
- Clarifying questions
- User journey walkthrough
- Edge cases identification

#### Acceptance Criteria (10 minutes)
- Define Given-When-Then criteria
- Ensure testability
- Validate with team

#### Technical Analysis (10 minutes)
- Architect provides guidance
- Team discusses approach
- Identify technical challenges

#### Task Breakdown (15 minutes)
- Break into 2-4 hour tasks
- Include quality tasks
- Validate independence

#### Estimation (10 minutes)
- Team estimates using story points
- Consider all factors
- Document rationale

#### Risk Assessment (5 minutes)
- Identify risks
- Assess impact
- Plan mitigations

#### Readiness Check (5 minutes)
- Review Definition of Ready
- Confirm all criteria met
- Update backlog status

## Notes

- Refinement is ongoing, not just before sprints
- All team members should participate
- Product Owner has final say on requirements
- Architect has final say on technical approach
- Team has final say on estimates
- Quality is non-negotiable
- Continuous improvement is essential
- Documentation should be lightweight but complete