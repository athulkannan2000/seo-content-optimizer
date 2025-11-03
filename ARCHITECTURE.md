# System Architecture

## Overview

The Adaptive Content Optimizer implements a two-phase autonomous system:

1. **Orchestration Phase**: Decomposes high-level goals into structured subtasks
2. **Optimization Phase**: Iteratively refines outputs through adaptive feedback loops

## Component Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                          │
│                    (CLI / Jupyter Notebook)                     │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    AdaptiveOptimizer                            │
│  - Main orchestration logic                                     │
│  - Iteration management                                         │
│  - Results aggregation                                          │
└──────┬──────────────────────────────────────────┬───────────────┘
       │                                          │
       ▼                                          ▼
┌──────────────────────┐              ┌──────────────────────────┐
│ AutonomousOrchestrator│              │   FeedbackSimulator      │
│ - Task decomposition  │              │ - Multi-metric eval      │
│ - Dependency mgmt     │              │ - Weak area detection    │
│ - Context building    │              │ - Feedback generation    │
└──────┬───────────────┘              └──────────────────────────┘
       │                                          ▲
       ▼                                          │
┌──────────────────────┐                         │
│    OllamaClient       │                         │
│ - LLM communication   │─────────────────────────┘
│ - Model management    │   (Content for evaluation)
│ - Response parsing    │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│   Ollama Service      │
│ - Model serving       │
│ - Inference engine    │
└───────────────────────┘
```

## Data Flow

### Phase 1: Orchestration

```
User Goal
    │
    ▼
[Task Decomposition]
    │
    ├─► Subtask 1: Feature Analysis
    │       │
    │       ▼
    │   [LLM Generate] → Feature List
    │
    ├─► Subtask 2: Audience Insights
    │       │
    │       ▼
    │   [LLM Generate] → Audience Profile
    │
    └─► Subtask 3: Content Generation (Iterative)
            │
            ▼
        [Adaptive Loop] ──────┐
                              │
                              ▼
                        Phase 2: Optimization
```

### Phase 2: Adaptive Optimization

```
Initial Strategy
    │
    ▼
┌───────────────────────────────────────┐
│         Iteration Loop                │
│                                       │
│  1. Generate Content                  │
│     ├─ Build prompt from context      │
│     ├─ Apply current strategy         │
│     └─ Call LLM                       │
│                                       │
│  2. Evaluate Content                  │
│     ├─ Readability score              │
│     ├─ Engagement score               │
│     ├─ Sentiment score                │
│     ├─ Clarity score                  │
│     └─ Composite score                │
│                                       │
│  3. Check Convergence                 │
│     ├─ Score >= Threshold? → EXIT     │
│     ├─ Improvement plateau? → EXIT    │
│     └─ Max iterations? → EXIT         │
│                                       │
│  4. Adapt Strategy                    │
│     ├─ Identify weak areas            │
│     ├─ Adjust temperature             │
│     ├─ Add focus instructions         │
│     └─ Update strategy                │
│                                       │
│  5. Loop back to step 1               │
│                                       │
└───────────────────────────────────────┘
    │
    ▼
Final Optimized Content
```

## Key Design Patterns

### 1. Strategy Pattern (Adaptive Optimization)

The system uses a strategy object that evolves based on feedback:

```python
strategy = {
    'temperature': float,           # Exploration vs. exploitation
    'focus_areas': list[str],       # Specific improvement targets
    'additional_instructions': list[str],  # Dynamic prompt additions
    'tone': str                     # Communication style
}
```

### 2. Observer Pattern (Feedback Loop)

Each iteration observes the output and triggers adaptations:

```python
# Generate → Evaluate → Observe → Adapt
content = generate(strategy)
feedback = evaluate(content)
if not converged(feedback):
    strategy = adapt(strategy, feedback)
```

### 3. Template Method Pattern (Orchestration)

The orchestrator defines the workflow skeleton:

```python
def execute(goal):
    subtasks = decompose(goal)
    for task in subtasks:
        if task.requires_iteration:
            result = execute_with_adaptation(task)
        else:
            result = execute_once(task)
    return aggregate_results()
```

## Module Responsibilities

### `adaptive_optimizer.py`
- **Role**: Main entry point and coordination
- **Responsibilities**:
  - Initialize components
  - Manage iteration loop
  - Track best results
  - Display and log results
- **Key Methods**:
  - `optimize()`: Main workflow
  - `_adaptive_generation_loop()`: Iteration management
  - `_adapt_strategy()`: Strategy refinement

### `orchestrator.py`
- **Role**: Task decomposition and dependency management
- **Responsibilities**:
  - Break down high-level goals
  - Manage task dependencies
  - Build context for subtasks
- **Key Methods**:
  - `execute()`: Run orchestration workflow
  - `_decompose_goal()`: Create subtask structure
  - `get_dependency_context()`: Build context strings

### `llm_client.py`
- **Role**: LLM communication abstraction
- **Responsibilities**:
  - Interface with Ollama API
  - Handle streaming/non-streaming responses
  - Model availability checks
- **Key Methods**:
  - `generate()`: Text generation
  - `chat()`: Chat completion
  - `check_model_availability()`: Model validation

### `feedback_simulator.py`
- **Role**: Content evaluation
- **Responsibilities**:
  - Calculate multiple quality metrics
  - Identify weak areas
  - Generate feedback summaries
- **Key Methods**:
  - `evaluate()`: Multi-metric evaluation
  - `get_weak_areas()`: Weakness detection
  - `_calculate_*()`: Individual metric calculators

### `config.py`
- **Role**: Centralized configuration
- **Responsibilities**:
  - Model settings
  - Optimization parameters
  - Evaluation weights
  - Constants and thresholds

## State Management

### Execution State

```python
execution_state = {
    'context': {
        'product': str,
        'target_audience': str
    },
    'feature_analysis': dict,
    'audience_insights': dict,
    'iteration_history': [
        {
            'iteration': int,
            'content': str,
            'score': float,
            'metrics': dict,
            'strategy': dict
        }
    ]
}
```

### Iteration History

Each iteration records:
- Generated content
- All metric scores
- Strategy configuration
- Timestamp (in logs)

This enables:
- Performance analysis
- Strategy effectiveness tracking
- Debugging and reproducibility

## Extensibility Points

### 1. Custom Metrics

Extend `FeedbackSimulator`:

```python
class CustomSimulator(FeedbackSimulator):
    def evaluate(self, content):
        metrics = super().evaluate(content)
        metrics['custom_metric'] = self._calculate_custom(content)
        return metrics
```

### 2. Custom Orchestration

Modify `_decompose_goal()` to add subtasks:

```python
subtasks.append(Subtask(
    name="custom_analysis",
    description="Custom analysis step",
    requires_iteration=False,
    dependencies=[],
    prompt_template="..."
))
```

### 3. Alternative LLM Providers

Implement `LLMClient` interface:

```python
class OpenAIClient:
    def generate(self, prompt, **kwargs):
        # Call OpenAI API
        pass
```

### 4. Real-World Feedback

Replace `FeedbackSimulator` with API client:

```python
class RealFeedback:
    def evaluate(self, content):
        # Call analytics API
        # Return actual user engagement metrics
        pass
```

## Performance Considerations

### Memory Management
- Iteration history grows linearly with iterations
- Consider limiting history size for long runs
- Clear old iterations if memory constrained

### API Efficiency
- Batch requests where possible
- Cache model responses for identical prompts
- Use streaming for long-running generations

### Convergence Optimization
- Early stopping on plateau detection
- Adaptive threshold based on improvement rate
- Temperature scheduling for faster convergence

## Error Handling

### Graceful Degradation
- Model unavailable → Suggest installation
- API timeout → Retry with exponential backoff
- Parse error → Return raw text fallback

### Validation
- Input validation before LLM calls
- Response validation after generation
- Metric bounds checking (0.0-1.0)

## Testing Strategy

### Unit Tests
- Individual metric calculations
- Strategy adaptation logic
- LLM client mocking

### Integration Tests
- Full optimization workflow
- Multi-iteration convergence
- Error recovery

### Performance Tests
- Iteration timing
- Memory usage tracking
- Model comparison benchmarks

---

**This architecture balances simplicity with extensibility, making it easy to understand while supporting advanced customization.**
