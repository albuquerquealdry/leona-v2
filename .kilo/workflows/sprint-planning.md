# Sprint Planning Workflow

## Overview
Structured workflow for planning development sprints, ensuring proper refinement, estimation, and commitment to achievable goals.

## Inputs
- Product backlog with prioritized items
- Team capacity and availability
- Previous sprint velocity and metrics
- Technical debt backlog
- Dependencies and constraints
- Stakeholder feedback and requests

## Participants
- Product Owner (provides requirements and priorities)
- Planner (facilitates planning and breakdown)
- Architect (provides technical guidance)
- Engineer Team (estimates and commits to work)
- Reviewer (identifies quality considerations)

## Process

### Phase 1: Preparation (Before Meeting)

#### Product Owner Responsibilities
1. Review and prioritize backlog items
2. Ensure user stories have clear acceptance criteria
3. Identify must-have vs nice-to-have items
4. Gather stakeholder feedback
5. Prepare sprint goal candidates

#### Planner Responsibilities
1. Analyze team capacity and velocity
2. Review technical debt items
3. Identify dependencies between items
4. Prepare risk assessment
5. Create initial sprint candidate list

#### Architect Responsibilities
1. Review technical implications of items
2. Identify architectural considerations
3. Assess technical debt impact
4. Prepare design guidance for complex items
5. Identify potential refactoring opportunities

### Phase 2: Sprint Planning Meeting (2-4 hours)

#### Step 1: Sprint Goal Definition (30 minutes)
- Product Owner presents sprint vision and goals
- Team discusses and clarifies objectives
- Planner ensures goals are achievable given capacity
- Architect validates technical feasibility
- Team commits to sprint goal

**Output**: Clear, measurable sprint goal

#### Step 2: Backlog Refinement (60-90 minutes)
For each backlog item:
1. Product Owner explains item and acceptance criteria
2. Planner breaks down into actionable tasks
3. Architect provides technical guidance
4. Engineer Team asks clarifying questions
5. Reviewer identifies quality considerations
6. Team estimates effort using story points

**Breakdown Criteria**:
- Each task completable in 2-4 hours
- Tasks are independent where possible
- Acceptance criteria are clear
- Dependencies are identified

**Output**: Refined backlog with tasks and estimates

#### Step 3: Capacity Planning (30 minutes)
1. Planner calculates available capacity
2. Team commits to items based on velocity
3. Architect identifies technical work needed
4. Reviewer ensures time for testing and review
5. Product Owner prioritizes if capacity exceeded

**Capacity Formula**:
```
Available Hours = (Team Members × Working Days × Hours/Day) 
                 - (Meetings + Admin + Buffer)
```

**Output**: Committed sprint backlog

#### Step 4: Risk Assessment (15 minutes)
1. Planner presents identified risks
2. Team discusses mitigation strategies
3. Architect identifies technical risks
4. Product Owner prioritizes risks
5. Team documents risk register

**Output**: Risk register with mitigation plans

#### Step 5: Final Commitment (15 minutes)
1. Team reviews sprint backlog
2. Planner confirms capacity alignment
3. Architect validates technical approach
4. Product Owner confirms acceptance criteria
5. Team commits to sprint goal

**Output**: Final sprint commitment

### Phase 3: Post-Planning Actions

#### Planner Responsibilities
1. Create sprint backlog in tracking system
2. Document sprint goal and commitments
3. Update dependencies and risk register
4. Communicate sprint plan to stakeholders

#### Architect Responsibilities
1. Create ADRs for significant decisions
2. Prepare technical designs for complex items
3. Set up any necessary infrastructure
4. Document architectural considerations

#### Engineer Team Responsibilities
1. Review assigned tasks
2. Identify any blockers or questions
3. Set up development environment
4. Begin initial implementation

## Success Criteria

### Quantitative Metrics
- Sprint goal is clearly defined and measurable
- Team velocity is accurately estimated
- All backlog items have clear acceptance criteria
- Tasks are sized appropriately (2-4 hours)
- Risk register is comprehensive
- Team commits to achievable workload

### Qualitative Metrics
- All team members understand sprint goal
- Technical approach is validated
- Dependencies are identified and documented
- Quality considerations are addressed
- Team has confidence in commitments

## Outputs

### Sprint Goal
Clear, measurable statement of what the sprint will achieve:
```
"In this sprint, we will deliver [feature/functionality] 
to enable [user benefit], ensuring [quality criteria]."
```

### Sprint Backlog
Prioritized list of items with:
- User stories with acceptance criteria
- Task breakdown with estimates
- Dependencies between tasks
- Assigned team members
- Technical debt items included

### Risk Register
Documented risks with:
- Risk description and impact
- Probability and severity
- Mitigation strategies
- Owner and timeline

### Sprint Commitment
Documented commitment including:
- Sprint goal
- Committed backlog items
- Team capacity and velocity
- Known risks and mitigations
- Success criteria

## Anti-Patterns to Avoid

### Overcommitment
- **Problem**: Committing to more work than capacity allows
- **Prevention**: Use historical velocity, include buffer time

### Vague Goals
- **Problem**: Sprint goals that are not measurable
- **Prevention**: Ensure goals have clear success criteria

### Inadequate Breakdown
- **Problem**: Tasks that are too large or unclear
- **Prevention**: Break down until tasks are 2-4 hours

### Skipping Technical Debt
- **Problem**: Ignoring technical debt in sprint planning
- **Prevention**: Allocate 10-20% of capacity to technical debt

### Missing Dependencies
- **Problem**: Not identifying dependencies between items
- **Prevention**: Planner should explicitly map dependencies

### Unrealistic Estimates
- **Problem**: Estimates that don't account for complexity
- **Prevention**: Use planning poker, consider technical factors

### Ignoring Quality
- **Problem**: Not including time for testing and review
- **Prevention**: Allocate 20-30% of capacity to quality activities

## Template

### Sprint Planning Checklist

#### Before Meeting
- [ ] Product Owner has prioritized backlog
- [ ] Planner has analyzed team capacity
- [ ] Architect has reviewed technical implications
- [ ] Backlog items have acceptance criteria
- [ ] Dependencies have been identified

#### During Meeting
- [ ] Sprint goal defined and agreed
- [ ] Backlog items refined and broken down
- [ ] Tasks estimated using story points
- [ ] Capacity calculated and validated
- [ ] Risks identified and documented
- [ ] Team commits to sprint backlog

#### After Meeting
- [ ] Sprint backlog created in tracking system
- [ ] Sprint goal documented
- [ ] Risk register updated
- [ ] Stakeholders informed
- [ ] Technical designs prepared
- [ ] Development environment set up

## Notes

- Sprint planning is time-boxed to 2-4 hours
- All team members should participate
- Product Owner has final say on priorities
- Team has final say on capacity and commitments
- Architectural concerns should be raised early
- Quality is non-negotiable
- Technical debt must be addressed regularly
- Continuous improvement of the planning process