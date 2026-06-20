# Agent Design Standards

## Overview
Comprehensive standards for designing, implementing, and managing AI agents within the Cortex ecosystem.

## Core Principles

### 1. No Direct Database Access
- **Rule**: Agents NEVER access the database directly
- **Implementation**: All data access goes through repositories
- **Reasoning**: Maintains architectural boundaries and enables testing
- **Enforcement**: Architectural review blocks direct database access

### 2. Explicit Context
- **Rule**: Every agent receives explicit context for each operation
- **Implementation**: Context object passed to all agent methods
- **Content**: User profile, conversation history, current state, relevant data
- **Enforcement**: Agent signature validation requires context parameter

### 3. Agent Memory
- **Rule**: Every agent maintains appropriate memory of interactions
- **Implementation**: Memory strategies per agent type and use case
- **Types**: Short-term (session), Long-term (user history), Episodic (specific events)
- **Enforcement**: Memory interface required for all agents

### 4. Observability
- **Rule**: Every agent action is logged and traced
- **Implementation**: Structured logging, distributed tracing, metrics
- **Content**: Agent name, operation, inputs, outputs, duration, success/failure
- **Enforcement**: Observability decorator required for all agent methods

### 5. Orchestrated Communication
- **Rule**: Agents never communicate directly with each other
- **Implementation**: All communication through Agno orchestrator
- **Pattern**: Request → Orchestrator → Agent(s) → Response
- **Enforcement**: Direct agent communication is architectural violation

## Agent Architecture

### Base Agent Interface

```python
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class AgentContext:
    """Context provided to all agents."""
    user_id: str
    session_id: str
    conversation_history: list
    user_profile: Dict[str, Any]
    current_state: Dict[str, Any]
    metadata: Dict[str, Any]
    timestamp: datetime

@dataclass
class AgentResponse:
    """Response from agent execution."""
    success: bool
    data: Dict[str, Any]
    errors: list
    agent_name: str
    operation: str
    duration_ms: int
    context_used: Dict[str, Any]

class BaseAgent(ABC):
    """Base class for all Cortex agents."""
    
    def __init__(self, agent_name: str, config: Dict[str, Any]):
        self.agent_name = agent_name
        self.config = config
        self.memory = self._initialize_memory()
    
    @abstractmethod
    async def execute(self, 
                     operation: str, 
                     context: AgentContext, 
                     parameters: Dict[str, Any]) -> AgentResponse:
        """Execute an agent operation with explicit context."""
        pass
    
    @abstractmethod
    def _initialize_memory(self) -> Any:
        """Initialize agent memory."""
        pass
    
    @abstractmethod
    async def update_memory(self, 
                           context: AgentContext, 
                           new_data: Dict[str, Any]) -> None:
        """Update agent memory."""
        pass
```

### Memory Strategies

#### Short-term Memory (Session-based)
```python
from typing import Dict, Any, Optional
from collections import deque

class ShortTermMemory:
    """Short-term memory for current session."""
    
    def __init__(self, max_size: int = 100):
        self.memory = deque(maxlen=max_size)
    
    def add(self, interaction: Dict[str, Any]) -> None:
        """Add interaction to memory."""
        self.memory.append(interaction)
    
    def get_recent(self, n: int = 10) -> list:
        """Get recent interactions."""
        return list(self.memory)[-n:]
    
    def clear(self) -> None:
        """Clear memory."""
        self.memory.clear()
```

#### Long-term Memory (User History)
```python
from typing import Dict, Any, List
from datetime import datetime, timedelta

class LongTermMemory:
    """Long-term memory for user history."""
    
    def __init__(self, repository: Any):
        self.repository = repository
    
    async def add(self, 
                  user_id: str, 
                  interaction: Dict[str, Any]) -> None:
        """Add interaction to long-term memory."""
        await self.repository.save_interaction(user_id, interaction)
    
    async def get_history(self, 
                         user_id: str, 
                         days: int = 30) -> List[Dict[str, Any]]:
        """Get user interaction history."""
        since = datetime.now() - timedelta(days=days)
        return await self.repository.find_interactions_since(
            user_id, since
        )
    
    async def get_patterns(self, 
                          user_id: str) -> Dict[str, Any]:
        """Get patterns from user history."""
        return await self.repository.analyze_patterns(user_id)
```

#### Episodic Memory (Specific Events)
```python
from typing import Dict, Any, Optional

class EpisodicMemory:
    """Episodic memory for specific events."""
    
    def __init__(self, repository: Any):
        self.repository = repository
    
    async def add_episode(self, 
                         user_id: str, 
                         episode: Dict[str, Any]) -> None:
        """Add episode to memory."""
        await self.repository.save_episode(user_id, episode)
    
    async def get_episode(self, 
                         user_id: str, 
                         episode_id: str) -> Optional[Dict[str, Any]]:
        """Get specific episode."""
        return await self.repository.find_episode(user_id, episode_id)
    
    async def find_similar_episodes(self, 
                                   user_id: str, 
                                   context: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Find similar episodes using vector similarity."""
        return await self.repository.find_similar_episodes(
            user_id, context
        )
```

### Observability Decorator

```python
import functools
import time
import structlog
from typing import Callable, Any

logger = structlog.get_logger(__name__)

def observable(agent_name: str):
    """Decorator for agent observability."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs) -> Any:
            start_time = time.time()
            operation = func.__name__
            
            logger.info(
                "agent_operation_started",
                agent_name=agent_name,
                operation=operation,
                parameters=kwargs
            )
            
            try:
                result = await func(*args, **kwargs)
                duration_ms = int((time.time() - start_time) * 1000)
                
                logger.info(
                    "agent_operation_completed",
                    agent_name=agent_name,
                    operation=operation,
                    duration_ms=duration_ms,
                    success=True
                )
                
                return result
                
            except Exception as e:
                duration_ms = int((time.time() - start_time) * 1000)
                
                logger.error(
                    "agent_operation_failed",
                    agent_name=agent_name,
                    operation=operation,
                    duration_ms=duration_ms,
                    error=str(e),
                    error_type=type(e).__name__
                )
                
                raise
        
        return wrapper
    return decorator
```

## Agent Types and Responsibilities

### 1. Goal Advisor Agent

#### Purpose
Help users define and refine goals using evidence-based goal-setting techniques.

#### Responsibilities
- Guide users through SMART goal creation
- Suggest goal improvements and refinements
- Identify potential obstacles and solutions
- Recommend goal achievement strategies
- Track goal progress and provide feedback

#### Context Required
- User profile and preferences
- Previous goal history and outcomes
- Current goals and progress
- Behavioral patterns and triggers
- Motivation factors and values

#### Memory Strategy
- **Short-term**: Current goal creation session
- **Long-term**: User's goal achievement history
- **Episodic**: Significant goal milestones

#### Tools Access
- Goal creation and management tools
- Pattern analysis tools
- Recommendation engine
- Progress tracking tools

#### Example Implementation
```python
class GoalAdvisorAgent(BaseAgent):
    """Agent for goal advice and refinement."""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__("goal_advisor", config)
        self.goal_service = config["goal_service"]
        self.pattern_analyzer = config["pattern_analyzer"]
    
    def _initialize_memory(self) -> ShortTermMemory:
        return ShortTermMemory(max_size=50)
    
    @observable("goal_advisor")
    async def execute(self, 
                     operation: str, 
                     context: AgentContext, 
                     parameters: Dict[str, Any]) -> AgentResponse:
        if operation == "refine_goal":
            return await self._refine_goal(context, parameters)
        elif operation == "suggest_improvements":
            return await self._suggest_improvements(context, parameters)
        else:
            return AgentResponse(
                success=False,
                data={},
                errors=[f"Unknown operation: {operation}"],
                agent_name=self.agent_name,
                operation=operation,
                duration_ms=0,
                context_used={}
            )
    
    async def _refine_goal(self, 
                          context: AgentContext, 
                          parameters: Dict[str, Any]) -> AgentResponse:
        """Refine user goal using SMART criteria."""
        goal_data = parameters["goal_data"]
        
        # Get user's goal history for context
        history = await self.goal_service.get_user_goals(context.user_id)
        
        # Analyze patterns
        patterns = await self.pattern_analyzer.analyze_goal_patterns(
            context.user_id
        )
        
        # Apply SMART framework
        refined = self._apply_smart_criteria(goal_data, history, patterns)
        
        # Update memory
        self.memory.add({
            "operation": "refine_goal",
            "input": goal_data,
            "output": refined,
            "timestamp": datetime.now()
        })
        
        return AgentResponse(
            success=True,
            data={"refined_goal": refined},
            errors=[],
            agent_name=self.agent_name,
            operation="refine_goal",
            duration_ms=0,
            context_used={
                "user_id": context.user_id,
                "goal_history_count": len(history),
                "patterns_found": len(patterns)
            }
        )
    
    async def update_memory(self, 
                           context: AgentContext, 
                           new_data: Dict[str, Any]) -> None:
        self.memory.add(new_data)
```

### 2. Habit Designer Agent

#### Purpose
Design effective habit formation strategies using behavioral science.

#### Responsibilities
- Analyze user's current habits and routines
- Design new habit formation strategies
- Identify optimal cues and rewards
- Suggest habit stacking opportunities
- Monitor habit consistency and provide feedback

#### Context Required
- User's daily schedule and routine
- Current habits and their triggers
- Past habit attempts and outcomes
- Environmental factors and constraints
- User's values and motivations

#### Memory Strategy
- **Short-term**: Current habit design session
- **Long-term**: User's habit history and success rates
- **Episodic**: Habit streaks and milestones

#### Tools Access
- Habit modeling and analysis tools
- Behavioral pattern recognition
- Nudge generation tools
- Consistency tracking

### 3. Flow Coach Agent

#### Purpose
Optimize flow states and productivity for users.

#### Responsibilities
- Identify personal flow triggers
- Analyze work patterns and energy levels
- Optimize schedule for peak performance
- Minimize distractions and interruptions
- Provide real-time flow state guidance

#### Context Required
- Work patterns and productivity data
- Energy levels throughout the day
- Environmental factors (noise, interruptions)
- Task types and complexity
- Personal flow triggers and conditions

#### Memory Strategy
- **Short-term**: Current work session
- **Long-term**: Productivity patterns and trends
- **Episodic**: Significant flow state experiences

#### Tools Access
- Flow analysis algorithms
- Schedule optimization tools
- Distraction detection
- Productivity metrics

### 4. Conversational Coach Agent

#### Purpose
Provide personalized coaching through natural language conversations.

#### Responsibilities
- Engage in natural, contextual conversations
- Understand user's current situation and challenges
- Provide relevant advice and guidance
- Ask probing questions for deeper understanding
- Track conversation progress and outcomes

#### Context Required
- Full conversation history
- User's current goals and challenges
- Previous coaching interactions
- User's communication style and preferences
- Relevant domain knowledge

#### Memory Strategy
- **Short-term**: Current conversation
- **Long-term**: Conversation history and themes
- **Episodic**: Breakthrough moments and insights

#### Tools Access
- Natural language processing
- Context management
- Recommendation engine
- Conversation analytics

### 5. Insight Generator Agent

#### Purpose
Generate actionable insights from user data.

#### Responsibilities
- Analyze patterns across all user data
- Identify correlations and trends
- Generate personalized recommendations
- Predict potential challenges and opportunities
- Provide meaningful metrics and visualizations

#### Context Required
- All user data (goals, habits, progress, etc.)
- Historical patterns and trends
- External factors (seasonality, events)
- User's preferences and goals
- Domain knowledge and best practices

#### Memory Strategy
- **Short-term**: Current analysis session
- **Long-term**: Historical insights and accuracy
- **Episodic**: Significant pattern discoveries

#### Tools Access
- Data analysis and ML models
- Pattern recognition algorithms
- Statistical analysis tools
- Visualization generation

### 6. Integration Agent

#### Purpose
Coordinate external integrations and data synchronization.

#### Responsibilities
- Manage third-party service connections
- Synchronize data across platforms
- Handle external API interactions
- Map external data to internal models
- Monitor integration health

#### Context Required
- Available integrations and permissions
- User's integration preferences
- Data synchronization status
- External service health
- Mapping rules and transformations

#### Memory Strategy
- **Short-term**: Current sync operations
- **Long-term**: Integration history and patterns
- **Episodic**: Integration failures and recoveries

#### Tools Access
- API clients for external services
- Data transformation tools
- Error handling and retry logic
- Health monitoring

## Agent Orchestration

### Orchestrator Responsibilities

```python
from typing import Dict, Any, List
import structlog

logger = structlog.get_logger(__name__)

class AgentOrchestrator:
    """Orchestrates agent communication and coordination."""
    
    def __init__(self, agents: Dict[str, BaseAgent]):
        self.agents = agents
        self.event_bus = None
    
    async def execute_workflow(self, 
                              workflow_name: str, 
                              context: AgentContext,
                              parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a multi-agent workflow."""
        logger.info(
            "workflow_started",
            workflow_name=workflow_name,
            user_id=context.user_id
        )
        
        try:
            workflow = self._get_workflow(workflow_name)
            results = {}
            
            for step in workflow["steps"]:
                agent = self.agents[step["agent"]]
                result = await agent.execute(
                    step["operation"],
                    context,
                    {**parameters, **results}
                )
                
                if not result.success:
                    logger.error(
                        "workflow_step_failed",
                        workflow_name=workflow_name,
                        step=step["operation"],
                        agent=step["agent"],
                        errors=result.errors
                    )
                    raise WorkflowExecutionError(
                        f"Step {step['operation']} failed"
                    )
                
                results[step["output"]] = result.data
            
            logger.info(
                "workflow_completed",
                workflow_name=workflow_name,
                user_id=context.user_id
            )
            
            return results
            
        except Exception as e:
            logger.error(
                "workflow_failed",
                workflow_name=workflow_name,
                error=str(e)
            )
            raise
    
    def _get_workflow(self, workflow_name: str) -> Dict[str, Any]:
        """Get workflow definition."""
        workflows = {
            "goal_creation": {
                "steps": [
                    {
                        "agent": "goal_advisor",
                        "operation": "refine_goal",
                        "output": "refined_goal"
                    },
                    {
                        "agent": "insight_generator",
                        "operation": "generate_recommendations",
                        "output": "recommendations"
                    },
                    {
                        "agent": "conversational_coach",
                        "operation": "create_response",
                        "output": "response"
                    }
                ]
            }
        }
        return workflows[workflow_name]
```

### Workflow Examples

#### Goal Creation Workflow
1. User submits goal idea
2. Goal Advisor refines using SMART criteria
3. Insight Generator analyzes patterns and suggests improvements
4. Conversational Coach creates natural language response
5. Orchestrator coordinates and returns final response

#### Habit Formation Workflow
1. User describes desired habit
2. Habit Designer analyzes user's routine
3. Insight Generator identifies optimal timing and cues
4. Flow Coach considers schedule optimization
5. Conversational Coach provides actionable plan

#### Coaching Session Workflow
1. User initiates coaching conversation
2. Conversational Coach engages in dialogue
3. Insight Generator provides relevant insights
4. Goal Advisor suggests relevant goal connections
5. Conversational Coach synthesizes and responds

## Agent Testing

### Unit Testing
```python
import pytest
from unittest.mock import Mock, AsyncMock

@pytest.mark.asyncio
async def test_goal_advisor_refine_goal():
    """Test goal refinement."""
    config = {
        "goal_service": Mock(),
        "pattern_analyzer": Mock()
    }
    agent = GoalAdvisorAgent(config)
    
    context = AgentContext(
        user_id="test-user",
        session_id="test-session",
        conversation_history=[],
        user_profile={},
        current_state={},
        metadata={},
        timestamp=datetime.now()
    )
    
    parameters = {
        "goal_data": {
            "title": "Get fit",
            "description": "Exercise more"
        }
    }
    
    result = await agent.execute("refine_goal", context, parameters)
    
    assert result.success is True
    assert "refined_goal" in result.data
    assert result.agent_name == "goal_advisor"
```

### Integration Testing
```python
@pytest.mark.asyncio
@pytest.mark.integration
async def test_goal_creation_workflow():
    """Test complete goal creation workflow."""
    agents = {
        "goal_advisor": GoalAdvisorAgent(config),
        "insight_generator": InsightGeneratorAgent(config),
        "conversational_coach": ConversationalCoachAgent(config)
    }
    
    orchestrator = AgentOrchestrator(agents)
    
    context = AgentContext(
        user_id="test-user",
        session_id="test-session",
        conversation_history=[],
        user_profile={},
        current_state={},
        metadata={},
        timestamp=datetime.now()
    )
    
    result = await orchestrator.execute_workflow(
        "goal_creation",
        context,
        {"goal_idea": "Get fit"}
    )
    
    assert "refined_goal" in result
    assert "recommendations" in result
    assert "response" in result
```

## Agent Performance

### Performance Requirements
- Agent response time < 3s (p95)
- Agent response time < 1s (p50)
- Memory operations < 100ms
- Context retrieval < 50ms

### Optimization Strategies
- Cache frequently accessed context
- Use vector similarity for memory retrieval
- Batch memory updates
- Optimize agent logic
- Monitor and profile agent performance

## Agent Security

### Security Requirements
- Validate all context inputs
- Sanitize all outputs
- Never expose sensitive information
- Implement rate limiting per agent
- Audit all agent operations

### Security Best Practices
- Never pass raw database results to agents
- Never include passwords or secrets in context
- Never log sensitive user data
- Never allow agents to execute arbitrary code
- Always validate user permissions before agent execution

## Agent Evolution

### Versioning
- Version all agent implementations
- Maintain backward compatibility when possible
- Document breaking changes
- Use feature flags for gradual rollout

### Monitoring
- Track agent success rates
- Monitor agent performance
- Analyze agent usage patterns
- Collect user feedback
- Identify improvement opportunities

### Continuous Improvement
- Analyze agent outcomes
- Refine agent logic based on data
- Update agent knowledge base
- Improve memory strategies
- Enhance agent capabilities