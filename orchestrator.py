"""
Autonomous Orchestrator - Decomposes goals and manages task execution
"""

import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from llm_client import OllamaClient
from rich.console import Console

console = Console()


@dataclass
class Subtask:
    """Represents a decomposed subtask"""
    name: str
    description: str
    requires_iteration: bool
    dependencies: List[str]
    prompt_template: str


class AutonomousOrchestrator:
    """Orchestrates autonomous task execution with LLM"""
    
    def __init__(self, llm_client: OllamaClient, verbose: bool = False):
        self.llm = llm_client
        self.verbose = verbose
        self.execution_state = {}
        
    def execute(self, user_goal: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute autonomous orchestration workflow
        
        Args:
            user_goal: High-level user objective
            context: Additional context (product info, target audience, etc.)
            
        Returns:
            Execution results with final output
        """
        if self.verbose:
            console.print(f"\n[bold cyan]🎯 User Goal:[/bold cyan] {user_goal}")
            console.print(f"[bold cyan]📋 Context:[/bold cyan] {json.dumps(context, indent=2)}\n")
        
        # Phase 1: Decompose goal into subtasks
        subtasks = self._decompose_goal(user_goal, context)
        
        if self.verbose:
            console.print("[bold green]✓ Task Decomposition Complete[/bold green]")
            for i, task in enumerate(subtasks, 1):
                console.print(f"  {i}. {task.name} {'(iterative)' if task.requires_iteration else ''}")
            console.print()
        
        # Phase 2: Execute subtasks in order
        self.execution_state = {'context': context, 'iteration_history': []}
        
        for task in subtasks:
            if self.verbose:
                console.print(f"[bold yellow]▶ Executing:[/bold yellow] {task.name}")
            
            # Check dependencies
            if not self._check_dependencies(task):
                raise Exception(f"Dependencies not met for task: {task.name}")
            
            # Execute task (will be handled by AdaptiveOptimizer if iterative)
            result = self._execute_subtask(task)
            self.execution_state[task.name] = result
            
            if self.verbose and not task.requires_iteration:
                console.print(f"[green]✓ Completed:[/green] {task.name}\n")
        
        return self.execution_state
    
    def _decompose_goal(self, goal: str, context: Dict[str, Any]) -> List[Subtask]:
        """
        Decompose high-level goal into structured subtasks
        
        Args:
            goal: User's high-level objective
            context: Additional context
            
        Returns:
            List of Subtask objects
        """
        # For this demo, we use predefined task decomposition
        # In a fully autonomous system, this would use LLM to dynamically decompose
        
        product = context.get('product', 'product')
        target_audience = context.get('target_audience', 'general consumers')
        
        subtasks = [
            Subtask(
                name="feature_analysis",
                description="Analyze product features and benefits",
                requires_iteration=False,
                dependencies=[],
                prompt_template=f"""Analyze the following product and list its key features and benefits:

Product: {product}
Target Audience: {target_audience}

Provide a structured analysis with:
1. Core features (3-5 items)
2. Key benefits (3-5 items)
3. Unique selling points (2-3 items)

Format as JSON."""
            ),
            Subtask(
                name="audience_insights",
                description="Generate target audience insights",
                requires_iteration=False,
                dependencies=[],
                prompt_template=f"""Analyze the target audience for this product:

Product: {product}
Target Audience: {target_audience}

Provide insights on:
1. Pain points this product solves
2. Emotional triggers
3. Preferred communication style
4. Key decision factors

Format as JSON."""
            ),
            Subtask(
                name="content_generation",
                description="Generate and optimize product description",
                requires_iteration=True,  # This will use adaptive optimization
                dependencies=["feature_analysis", "audience_insights"],
                prompt_template="Will be handled by AdaptiveOptimizer"
            )
        ]
        
        return subtasks
    
    def _check_dependencies(self, task: Subtask) -> bool:
        """Check if task dependencies are satisfied"""
        return all(dep in self.execution_state for dep in task.dependencies)
    
    def _execute_subtask(self, task: Subtask) -> Any:
        """
        Execute a single subtask
        
        Args:
            task: Subtask to execute
            
        Returns:
            Task execution result
        """
        if task.requires_iteration:
            # Will be handled by AdaptiveOptimizer
            return None
        
        # Execute non-iterative task
        response = self.llm.generate(
            prompt=task.prompt_template,
            temperature=0.5
        )
        
        # Try to parse JSON response
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            # Return raw text if not JSON
            return {"raw_output": response}
    
    def get_dependency_context(self, dependencies: List[str]) -> str:
        """
        Build context string from dependency results
        
        Args:
            dependencies: List of dependency task names
            
        Returns:
            Formatted context string
        """
        context_parts = []
        
        for dep in dependencies:
            if dep in self.execution_state:
                result = self.execution_state[dep]
                context_parts.append(f"{dep.upper()}:\n{json.dumps(result, indent=2)}")
        
        return "\n\n".join(context_parts)
