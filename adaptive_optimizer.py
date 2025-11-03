"""
Adaptive Optimizer - Main orchestration with iterative refinement
"""

import json
import argparse
from typing import Dict, Any, Optional
from datetime import datetime
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from llm_client import OllamaClient
from orchestrator import AutonomousOrchestrator
from feedback_simulator import FeedbackSimulator
from config import (
    MAX_ITERATIONS, CONVERGENCE_THRESHOLD, MIN_IMPROVEMENT,
    TEMPERATURE_RANGE, TEMPERATURE_ADJUSTMENT_RATE, DEFAULT_MODEL, LOG_FILE
)

console = Console()


class AdaptiveOptimizer:
    """Main adaptive optimization engine"""
    
    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        max_iterations: int = MAX_ITERATIONS,
        threshold: float = CONVERGENCE_THRESHOLD,
        verbose: bool = False
    ):
        self.llm = OllamaClient(model=model)
        self.orchestrator = AutonomousOrchestrator(self.llm, verbose=verbose)
        self.feedback_sim = FeedbackSimulator()
        self.max_iterations = max_iterations
        self.threshold = threshold
        self.verbose = verbose
        
        self.iteration_history = []
        self.best_output = None
        self.best_score = 0.0
        
    def optimize(self, product: str, target_audience: str = "general consumers") -> Dict[str, Any]:
        """
        Run full optimization workflow
        
        Args:
            product: Product name/description
            target_audience: Target audience description
            
        Returns:
            Optimization results
        """
        console.print("\n[bold magenta]🚀 Starting Adaptive Content Optimization[/bold magenta]\n")
        
        # Check model availability
        if not self.llm.check_model_availability():
            console.print(f"[bold red]❌ Model '{self.llm.model}' not found in Ollama[/bold red]")
            console.print(f"[yellow]Run: ollama pull {self.llm.model}[/yellow]\n")
            return {"error": "Model not available"}
        
        # Phase 1: Orchestration (feature analysis, audience insights)
        context = {
            'product': product,
            'target_audience': target_audience
        }
        
        orchestration_result = self.orchestrator.execute(
            user_goal="Create compelling product description that maximizes user engagement",
            context=context
        )
        
        # Phase 2: Adaptive content generation
        console.print("[bold cyan]🔄 Starting Adaptive Optimization Loop[/bold cyan]\n")
        
        final_content = self._adaptive_generation_loop(orchestration_result)
        
        # Phase 3: Results summary
        results = {
            'product': product,
            'target_audience': target_audience,
            'final_content': final_content,
            'final_score': self.best_score,
            'iterations': len(self.iteration_history),
            'iteration_history': self.iteration_history,
            'feature_analysis': orchestration_result.get('feature_analysis'),
            'audience_insights': orchestration_result.get('audience_insights')
        }
        
        self._display_results(results)
        self._save_log(results)
        
        return results
    
    def _adaptive_generation_loop(self, context: Dict[str, Any]) -> str:
        """
        Iterative content generation with adaptive refinement
        
        Args:
            context: Orchestration context (features, audience insights)
            
        Returns:
            Final optimized content
        """
        strategy = self._initialize_strategy()
        
        for iteration in range(1, self.max_iterations + 1):
            console.print(f"[bold yellow]🎯 Iteration {iteration}/{self.max_iterations}[/bold yellow]")
            
            # Generate content
            content = self._generate_content(context, strategy, iteration)
            
            if self.verbose:
                console.print(f"[dim]Generated: {content[:100]}...[/dim]")
            
            # Evaluate content
            feedback = self.feedback_sim.evaluate(content)
            score = feedback['composite_score']
            
            # Display feedback
            console.print(self.feedback_sim.generate_feedback_summary(feedback))
            
            # Track best result
            if score > self.best_score:
                self.best_score = score
                self.best_output = content
                console.print(f"[green]✨ New best score: {score:.3f}[/green]")
            
            # Record iteration
            self.iteration_history.append({
                'iteration': iteration,
                'content': content,
                'score': score,
                'metrics': feedback,
                'strategy': strategy.copy()
            })
            
            # Check convergence
            if score >= self.threshold:
                console.print(f"\n[bold green]✅ Convergence achieved at iteration {iteration}![/bold green]")
                console.print(f"[bold green]Final Score: {score:.3f}[/bold green]\n")
                break
            
            # Check improvement plateau
            if iteration > 2:
                recent_scores = [h['score'] for h in self.iteration_history[-3:]]
                if max(recent_scores) - min(recent_scores) < MIN_IMPROVEMENT:
                    console.print(f"\n[yellow]⚠️  Improvement plateau detected. Stopping early.[/yellow]\n")
                    break
            
            # Adapt strategy
            if iteration < self.max_iterations:
                strategy = self._adapt_strategy(strategy, feedback)
                console.print(f"[blue]🔄 Adapting strategy...[/blue]\n")
        
        return self.best_output
    
    def _initialize_strategy(self) -> Dict[str, Any]:
        """Initialize generation strategy"""
        return {
            'temperature': 0.7,
            'focus_areas': [],
            'additional_instructions': [],
            'tone': 'professional and engaging'
        }
    
    def _generate_content(
        self,
        context: Dict[str, Any],
        strategy: Dict[str, Any],
        iteration: int
    ) -> str:
        """
        Generate content using current strategy
        
        Args:
            context: Orchestration context
            strategy: Current generation strategy
            iteration: Current iteration number
            
        Returns:
            Generated content
        """
        # Build prompt from context
        features = context.get('feature_analysis', {})
        audience = context.get('audience_insights', {})
        product = context['context']['product']
        target_audience = context['context']['target_audience']
        
        prompt = f"""Create a compelling product description for marketing purposes.

PRODUCT: {product}
TARGET AUDIENCE: {target_audience}

FEATURES & BENEFITS:
{json.dumps(features, indent=2)}

AUDIENCE INSIGHTS:
{json.dumps(audience, indent=2)}

REQUIREMENTS:
- Length: 100-150 words
- Tone: {strategy['tone']}
- Focus on benefits, not just features
- Use engaging language that resonates with the target audience
"""
        
        # Add adaptive instructions
        if strategy['additional_instructions']:
            prompt += f"\n\nADDITIONAL FOCUS AREAS:\n"
            for instruction in strategy['additional_instructions']:
                prompt += f"- {instruction}\n"
        
        if iteration > 1:
            prompt += f"\n\nThis is iteration {iteration}. Improve upon previous attempts by addressing weak areas."
        
        # Generate
        response = self.llm.generate(
            prompt=prompt,
            temperature=strategy['temperature']
        )
        
        # Clean up response
        content = response.strip()
        
        # Remove any meta-commentary
        if "Here's" in content or "Here is" in content:
            lines = content.split('\n')
            content = '\n'.join(line for line in lines if not line.startswith("Here"))
        
        return content.strip()
    
    def _adapt_strategy(
        self,
        current_strategy: Dict[str, Any],
        feedback: Dict[str, float]
    ) -> Dict[str, Any]:
        """
        Adapt generation strategy based on feedback
        
        Args:
            current_strategy: Current strategy
            feedback: Evaluation feedback
            
        Returns:
            Updated strategy
        """
        new_strategy = current_strategy.copy()
        
        # Identify weak areas
        weak_areas = self.feedback_sim.get_weak_areas(feedback, threshold=0.7)
        
        # Map weak areas to instructions
        improvement_map = {
            'readability': 'Use simpler language and shorter sentences',
            'engagement': 'Add more emotional appeal and power words',
            'sentiment': 'Emphasize positive benefits and outcomes',
            'clarity': 'Structure content with clear benefits and features'
        }
        
        new_strategy['additional_instructions'] = [
            improvement_map[area] for area in weak_areas if area in improvement_map
        ]
        
        # Adjust temperature based on score variance
        if len(self.iteration_history) > 1:
            recent_scores = [h['score'] for h in self.iteration_history[-2:]]
            score_variance = abs(recent_scores[-1] - recent_scores[-2])
            
            if score_variance < 0.05:
                # Low variance: increase exploration
                new_strategy['temperature'] = min(
                    TEMPERATURE_RANGE[1],
                    current_strategy['temperature'] + TEMPERATURE_ADJUSTMENT_RATE
                )
            else:
                # High variance: decrease exploration
                new_strategy['temperature'] = max(
                    TEMPERATURE_RANGE[0],
                    current_strategy['temperature'] - TEMPERATURE_ADJUSTMENT_RATE
                )
        
        return new_strategy
    
    def _display_results(self, results: Dict[str, Any]):
        """Display final results in formatted table"""
        console.print("\n[bold magenta]📊 Optimization Results[/bold magenta]\n")
        
        # Summary table
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Product", results['product'])
        table.add_row("Target Audience", results['target_audience'])
        table.add_row("Iterations", str(results['iterations']))
        table.add_row("Final Score", f"{results['final_score']:.3f}")
        table.add_row("Improvement", f"+{results['final_score'] - self.iteration_history[0]['score']:.3f}")
        
        console.print(table)
        
        # Final content
        console.print("\n[bold cyan]📝 Final Optimized Content:[/bold cyan]")
        console.print(f"[white]{results['final_content']}[/white]\n")
    
    def _save_log(self, results: Dict[str, Any]):
        """Save optimization log to file"""
        log_data = {
            'timestamp': datetime.now().isoformat(),
            'model': self.llm.model,
            'results': results
        }
        
        try:
            with open(LOG_FILE, 'w', encoding='utf-8') as f:
                json.dump(log_data, f, indent=2, ensure_ascii=False)
            console.print(f"[dim]Log saved to {LOG_FILE}[/dim]\n")
        except Exception as e:
            console.print(f"[yellow]Warning: Could not save log: {e}[/yellow]\n")


def main():
    """CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Adaptive Content Optimizer - Autonomous LLM Orchestration & Optimization"
    )
    parser.add_argument(
        '--product',
        type=str,
        required=True,
        help='Product name or description'
    )
    parser.add_argument(
        '--target-audience',
        type=str,
        default='general consumers',
        help='Target audience description'
    )
    parser.add_argument(
        '--iterations',
        type=int,
        default=MAX_ITERATIONS,
        help=f'Maximum iterations (default: {MAX_ITERATIONS})'
    )
    parser.add_argument(
        '--threshold',
        type=float,
        default=CONVERGENCE_THRESHOLD,
        help=f'Convergence threshold (default: {CONVERGENCE_THRESHOLD})'
    )
    parser.add_argument(
        '--model',
        type=str,
        default=DEFAULT_MODEL,
        help=f'Ollama model to use (default: {DEFAULT_MODEL})'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    args = parser.parse_args()
    
    # Run optimization
    optimizer = AdaptiveOptimizer(
        model=args.model,
        max_iterations=args.iterations,
        threshold=args.threshold,
        verbose=args.verbose
    )
    
    results = optimizer.optimize(
        product=args.product,
        target_audience=args.target_audience
    )
    
    if 'error' not in results:
        console.print("[bold green]✅ Optimization complete![/bold green]")


if __name__ == '__main__':
    main()
