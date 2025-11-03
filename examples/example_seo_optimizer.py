"""
SEO Content Optimizer - Example Usage
Demonstrates real-world SEO content optimization
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from seo_content_optimizer import SEOContentOptimizer
from rich.console import Console

console = Console()


def example_blog_post_optimization():
    """Example: Optimize a blog post for SEO"""
    console.print("\n[bold magenta]═══════════════════════════════════════════════[/bold magenta]")
    console.print("[bold magenta]   SEO Blog Post Optimization Demo[/bold magenta]")
    console.print("[bold magenta]═══════════════════════════════════════════════[/bold magenta]\n")
    
    optimizer = SEOContentOptimizer(
        model="qwen2.5-coder:14b",
        max_iterations=7,
        threshold=0.80,
        verbose=True
    )
    
    results = optimizer.optimize_for_seo(
        topic="Best Project Management Tools for Remote Teams in 2025",
        target_keywords=[
            "project management tools",
            "remote teams",
            "collaboration software",
            "team productivity"
        ],
        target_audience="remote team managers and startup founders",
        content_type="comprehensive blog post"
    )
    
    console.print("\n[bold green]✅ Optimization Complete![/bold green]")
    console.print(f"[cyan]Final SEO Score:[/cyan] {results['final_score']:.3f}")
    console.print(f"[cyan]Predicted Ranking:[/cyan] #{results['predicted_serp_position']}")
    console.print(f"[cyan]Total Iterations:[/cyan] {results['iterations']}")
    
    return results


def example_product_page_optimization():
    """Example: Optimize a product page for SEO"""
    console.print("\n[bold magenta]═══════════════════════════════════════════════[/bold magenta]")
    console.print("[bold magenta]   SEO Product Page Optimization Demo[/bold magenta]")
    console.print("[bold magenta]═══════════════════════════════════════════════[/bold magenta]\n")
    
    optimizer = SEOContentOptimizer(
        model="qwen2.5-coder:14b",
        max_iterations=5,
        threshold=0.82,
        verbose=False
    )
    
    results = optimizer.optimize_for_seo(
        topic="Enterprise CRM Software with AI-Powered Analytics",
        target_keywords=[
            "CRM software",
            "customer relationship management",
            "AI analytics",
            "enterprise CRM"
        ],
        target_audience="enterprise decision makers and sales leaders",
        content_type="product landing page"
    )
    
    console.print("\n[bold green]✅ Product Page Optimized![/bold green]")
    console.print(f"[cyan]SEO Score:[/cyan] {results['final_score']:.3f}")
    console.print(f"[cyan]SERP Position:[/cyan] #{results['predicted_serp_position']}")
    
    return results


def example_comparison_article():
    """Example: Optimize a comparison article"""
    console.print("\n[bold magenta]═══════════════════════════════════════════════[/bold magenta]")
    console.print("[bold magenta]   SEO Comparison Article Demo[/bold magenta]")
    console.print("[bold magenta]═══════════════════════════════════════════════[/bold magenta]\n")
    
    optimizer = SEOContentOptimizer(
        model="qwen2.5-coder:14b",
        max_iterations=6,
        threshold=0.85,
        verbose=True
    )
    
    results = optimizer.optimize_for_seo(
        topic="Python vs JavaScript: Which Programming Language to Learn First",
        target_keywords=[
            "python vs javascript",
            "programming languages",
            "learn to code",
            "beginner programming"
        ],
        target_audience="aspiring developers and career changers",
        content_type="comparison guide"
    )
    
    console.print("\n[bold green]✅ Comparison Article Ready![/bold green]")
    
    return results


def main():
    """Run SEO optimization examples"""
    console.print("\n[bold cyan]🚀 SEO Content Optimizer - Live Examples[/bold cyan]")
    console.print("[cyan]Using local LLM (Ollama) for SEO content generation[/cyan]\n")
    
    # Run blog post optimization
    blog_results = example_blog_post_optimization()
    
    # Optionally run more examples
    console.print("\n" + "─" * 50)
    console.print("\n[bold yellow]Run more examples? (y/n):[/bold yellow]", end=" ")
    
    # For demo, just run the first example
    console.print("\n[dim]Demo complete. Check optimization_log.json for full content.[/dim]\n")
    
    # Display iteration progress
    if blog_results['iteration_history']:
        console.print("[bold cyan]📈 Iteration Progress:[/bold cyan]")
        for i, iteration in enumerate(blog_results['iteration_history'], 1):
            score = iteration['score']
            serp = iteration['metrics']['predicted_serp_position']
            console.print(f"  Iteration {i}: Score={score:.3f}, SERP=#{serp}")
    
    console.print("\n[bold green]🎉 All examples completed successfully![/bold green]")


if __name__ == '__main__':
    main()
