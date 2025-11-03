"""
SEO Content Optimizer - Commercial Implementation
Transforms adaptive optimizer for SEO content generation and optimization
"""

import re
import requests
from typing import Dict, List, Optional, Tuple
from datetime import datetime
from collections import Counter
from feedback_simulator import FeedbackSimulator
from adaptive_optimizer import AdaptiveOptimizer
from llm_client import OllamaClient
from rich.console import Console
from rich.table import Table

console = Console()


class SEOAnalyzer:
    """Analyzes content for SEO metrics"""
    
    def __init__(self):
        self.stop_words = {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'will', 'with', 'the', 'this', 'but', 'they', 'have'
        }
    
    def analyze_keyword_density(self, content: str, target_keywords: List[str]) -> float:
        """
        Calculate keyword density (optimal: 1-2%)
        
        Args:
            content: Content to analyze
            target_keywords: List of target keywords
            
        Returns:
            Keyword density score (0.0-1.0)
        """
        content_lower = content.lower()
        total_words = len(content.split())
        
        if total_words == 0:
            return 0.0
        
        # Count keyword occurrences
        keyword_count = sum(
            content_lower.count(keyword.lower()) 
            for keyword in target_keywords
        )
        
        # Calculate density
        density = (keyword_count / total_words) * 100
        
        # Optimal density: 1-2%
        if 1.0 <= density <= 2.5:
            return 1.0
        elif 0.5 <= density < 1.0 or 2.5 < density <= 3.5:
            return 0.7
        else:
            return max(0.0, 1.0 - abs(density - 1.5) / 5.0)
    
    def analyze_content_length(self, content: str) -> float:
        """
        Analyze content length (optimal: 1500-2500 words for SEO)
        
        Returns:
            Length score (0.0-1.0)
        """
        word_count = len(content.split())
        
        if 1500 <= word_count <= 2500:
            return 1.0
        elif 1000 <= word_count < 1500 or 2500 < word_count <= 3000:
            return 0.8
        elif 700 <= word_count < 1000 or 3000 < word_count <= 3500:
            return 0.6
        else:
            return 0.4
    
    def analyze_headings(self, content: str) -> float:
        """
        Analyze heading structure (H1, H2, H3)
        
        Returns:
            Heading structure score (0.0-1.0)
        """
        h1_count = len(re.findall(r'^#\s+.+$', content, re.MULTILINE))
        h2_count = len(re.findall(r'^##\s+.+$', content, re.MULTILINE))
        h3_count = len(re.findall(r'^###\s+.+$', content, re.MULTILINE))
        
        score = 0.0
        
        # Should have exactly 1 H1
        if h1_count == 1:
            score += 0.4
        elif h1_count == 0:
            score += 0.1
        
        # Should have 3-8 H2 headings
        if 3 <= h2_count <= 8:
            score += 0.4
        elif h2_count > 0:
            score += 0.2
        
        # H3 headings are optional but good
        if h3_count > 0:
            score += 0.2
        
        return score
    
    def analyze_internal_links(self, content: str) -> float:
        """
        Analyze internal linking (optimal: 2-5 links per 500 words)
        
        Returns:
            Internal links score (0.0-1.0)
        """
        # Count markdown links
        links = re.findall(r'\[.+?\]\(.+?\)', content)
        word_count = len(content.split())
        
        if word_count == 0:
            return 0.0
        
        # Calculate links per 500 words
        links_per_500 = (len(links) / word_count) * 500
        
        if 2 <= links_per_500 <= 5:
            return 1.0
        elif 1 <= links_per_500 < 2 or 5 < links_per_500 <= 7:
            return 0.7
        elif links_per_500 > 0:
            return 0.4
        else:
            return 0.0
    
    def analyze_meta_description(self, content: str) -> Tuple[str, float]:
        """
        Generate and score meta description
        
        Returns:
            Tuple of (meta_description, score)
        """
        # Extract first paragraph as meta description
        paragraphs = [p.strip() for p in content.split('\n\n') if p.strip() and not p.strip().startswith('#')]
        
        if not paragraphs:
            return "", 0.0
        
        meta_desc = paragraphs[0][:160]  # Max 160 characters
        
        # Score based on length (optimal: 120-160 chars)
        length = len(meta_desc)
        if 120 <= length <= 160:
            return meta_desc, 1.0
        elif 100 <= length < 120:
            return meta_desc, 0.8
        else:
            return meta_desc, 0.5
    
    def analyze_semantic_keywords(self, content: str, topic: str) -> float:
        """
        Analyze semantic keyword coverage (LSI keywords)
        
        Returns:
            Semantic score (0.0-1.0)
        """
        content_lower = content.lower()
        
        # Common semantic keywords by topic category
        semantic_keywords = {
            'technology': ['software', 'digital', 'online', 'platform', 'system', 'solution'],
            'health': ['wellness', 'healthcare', 'medical', 'treatment', 'prevention', 'diagnosis'],
            'business': ['strategy', 'growth', 'revenue', 'market', 'customer', 'sales'],
            'marketing': ['campaign', 'audience', 'engagement', 'conversion', 'branding', 'content']
        }
        
        # Detect topic category
        topic_lower = topic.lower()
        category = next((cat for cat in semantic_keywords if cat in topic_lower), 'business')
        
        # Count semantic keywords present
        keywords_found = sum(
            1 for keyword in semantic_keywords[category]
            if keyword in content_lower
        )
        
        # Score based on coverage
        coverage = keywords_found / len(semantic_keywords[category])
        return min(1.0, coverage * 1.5)  # Boost score slightly
    
    def predict_serp_position(self, content: str, target_keywords: List[str]) -> int:
        """
        Predict SERP (Search Engine Results Page) position
        
        Returns:
            Predicted position (1-100)
        """
        # Simple prediction based on SEO factors
        scores = {
            'keyword_density': self.analyze_keyword_density(content, target_keywords),
            'length': self.analyze_content_length(content),
            'headings': self.analyze_headings(content),
            'links': self.analyze_internal_links(content)
        }
        
        avg_score = sum(scores.values()) / len(scores)
        
        # Convert to SERP position (inverse relationship)
        # Score 1.0 = position 1, score 0.0 = position 100
        position = int(100 - (avg_score * 99))
        return max(1, min(100, position))


class SEOFeedbackSimulator(FeedbackSimulator):
    """Enhanced feedback simulator with SEO-specific metrics"""
    
    def __init__(self):
        # Adjust weights for SEO
        weights = {
            'keyword_density': 0.20,
            'content_length': 0.15,
            'readability': 0.15,
            'headings': 0.15,
            'internal_links': 0.10,
            'semantic_keywords': 0.15,
            'meta_optimization': 0.10
        }
        self.weights = weights
        self.seo_analyzer = SEOAnalyzer()
    
    def evaluate(self, content: str, target_keywords: List[str], topic: str) -> Dict[str, float]:
        """
        Evaluate content for SEO effectiveness
        
        Args:
            content: Content to evaluate
            target_keywords: Target keywords for SEO
            topic: Content topic
            
        Returns:
            Dictionary of SEO metrics
        """
        # Base readability
        try:
            import textstat
            flesch_score = textstat.flesch_reading_ease(content)
            readability = min(1.0, max(0.0, flesch_score / 100))
        except:
            readability = 0.7
        
        # SEO-specific metrics
        metrics = {
            'keyword_density': self.seo_analyzer.analyze_keyword_density(content, target_keywords),
            'content_length': self.seo_analyzer.analyze_content_length(content),
            'readability': readability,
            'headings': self.seo_analyzer.analyze_headings(content),
            'internal_links': self.seo_analyzer.analyze_internal_links(content),
            'semantic_keywords': self.seo_analyzer.analyze_semantic_keywords(content, topic),
            'meta_optimization': self.seo_analyzer.analyze_meta_description(content)[1]
        }
        
        # Calculate composite score
        metrics['composite_score'] = sum(
            metrics[key] * self.weights[key]
            for key in self.weights.keys()
        )
        
        # Add predicted SERP position
        metrics['predicted_serp_position'] = self.seo_analyzer.predict_serp_position(
            content, target_keywords
        )
        
        return metrics
    
    def get_weak_areas(self, metrics: Dict[str, float], threshold: float = 0.7) -> List[str]:
        """Identify weak SEO areas"""
        weak = []
        for metric, score in metrics.items():
            if metric in ['composite_score', 'predicted_serp_position']:
                continue
            if score < threshold:
                weak.append(metric)
        return weak
    
    def generate_feedback_summary(self, metrics: Dict[str, float]) -> str:
        """Generate SEO-focused feedback summary"""
        weak_areas = self.get_weak_areas(metrics)
        
        summary = f"📊 SEO Score: {metrics['composite_score']:.2f}\n"
        summary += f"🎯 Predicted SERP Position: #{metrics['predicted_serp_position']}\n"
        summary += f"   Keyword Density: {metrics['keyword_density']:.2f} | "
        summary += f"Length: {metrics['content_length']:.2f} | "
        summary += f"Headings: {metrics['headings']:.2f}\n"
        summary += f"   Links: {metrics['internal_links']:.2f} | "
        summary += f"Semantic: {metrics['semantic_keywords']:.2f} | "
        summary += f"Meta: {metrics['meta_optimization']:.2f}\n"
        
        if weak_areas:
            summary += f"⚠️  Weak areas: {', '.join(weak_areas)}"
        else:
            summary += "✅ All metrics above threshold!"
        
        return summary


class SEOContentOptimizer(AdaptiveOptimizer):
    """SEO-focused content optimizer"""
    
    def __init__(
        self,
        model: str = "qwen2.5-coder:14b",
        max_iterations: int = 10,
        threshold: float = 0.85,
        verbose: bool = False
    ):
        super().__init__(model, max_iterations, threshold, verbose)
        # Replace feedback simulator with SEO version
        self.feedback_sim = SEOFeedbackSimulator()
        self.target_keywords = []
        self.topic = ""
    
    def optimize_for_seo(
        self,
        topic: str,
        target_keywords: List[str],
        target_audience: str = "general readers",
        content_type: str = "blog post"
    ) -> Dict:
        """
        Optimize content for SEO
        
        Args:
            topic: Content topic
            target_keywords: List of target keywords
            target_audience: Target audience description
            content_type: Type of content (blog post, article, guide, etc.)
            
        Returns:
            Optimization results
        """
        self.target_keywords = target_keywords
        self.topic = topic
        
        console.print(f"\n[bold magenta]🚀 SEO Content Optimization[/bold magenta]")
        console.print(f"[cyan]Topic:[/cyan] {topic}")
        console.print(f"[cyan]Keywords:[/cyan] {', '.join(target_keywords)}")
        console.print(f"[cyan]Content Type:[/cyan] {content_type}\n")
        
        # Check model availability
        if not self.llm.check_model_availability():
            console.print(f"[bold red]❌ Model '{self.llm.model}' not found[/bold red]")
            return {"error": "Model not available"}
        
        # Initialize context
        context = {
            'product': topic,  # Using existing structure
            'target_audience': target_audience,
            'target_keywords': target_keywords,
            'content_type': content_type,
            'topic': topic
        }
        
        # Run orchestration (feature analysis becomes keyword research)
        orchestration_result = self.orchestrator.execute(
            user_goal=f"Create SEO-optimized {content_type} about {topic}",
            context=context
        )
        
        # Adaptive SEO optimization loop
        console.print("[bold cyan]🔄 Starting SEO Optimization Loop[/bold cyan]\n")
        
        final_content = self._adaptive_seo_generation_loop(
            orchestration_result,
            target_keywords,
            topic
        )
        
        # Generate results
        results = {
            'topic': topic,
            'target_keywords': target_keywords,
            'final_content': final_content,
            'final_score': self.best_score,
            'iterations': len(self.iteration_history),
            'iteration_history': self.iteration_history,
            'predicted_serp_position': self.iteration_history[-1]['metrics']['predicted_serp_position']
        }
        
        self._display_seo_results(results)
        self._save_log(results)
        
        return results
    
    def _adaptive_seo_generation_loop(
        self,
        context: Dict,
        target_keywords: List[str],
        topic: str
    ) -> str:
        """SEO-focused adaptive generation loop"""
        strategy = self._initialize_seo_strategy()
        
        for iteration in range(1, self.max_iterations + 1):
            console.print(f"[bold yellow]🎯 Iteration {iteration}/{self.max_iterations}[/bold yellow]")
            
            # Generate content
            content = self._generate_seo_content(context, strategy, iteration)
            
            if self.verbose:
                console.print(f"[dim]Generated: {content[:150]}...[/dim]")
            
            # Evaluate with SEO metrics
            feedback = self.feedback_sim.evaluate(content, target_keywords, topic)
            score = feedback['composite_score']
            serp_position = feedback['predicted_serp_position']
            
            # Display feedback
            console.print(self.feedback_sim.generate_feedback_summary(feedback))
            
            # Track best result
            if score > self.best_score:
                self.best_score = score
                self.best_output = content
                console.print(f"[green]✨ New best score: {score:.3f} (SERP #{serp_position})[/green]")
            
            # Record iteration
            self.iteration_history.append({
                'iteration': iteration,
                'content': content,
                'score': score,
                'metrics': feedback,
                'strategy': strategy.copy()
            })
            
            # Check convergence (score OR SERP position)
            if score >= self.threshold or serp_position <= 5:
                console.print(f"\n[bold green]✅ Target achieved at iteration {iteration}![/bold green]")
                console.print(f"[bold green]Final Score: {score:.3f} | SERP Position: #{serp_position}[/bold green]\n")
                break
            
            # Adapt strategy
            if iteration < self.max_iterations:
                strategy = self._adapt_seo_strategy(strategy, feedback)
                console.print(f"[blue]🔄 Adapting SEO strategy...[/blue]\n")
        
        return self.best_output
    
    def _initialize_seo_strategy(self) -> Dict:
        """Initialize SEO-focused strategy"""
        return {
            'temperature': 0.7,
            'focus_areas': ['keyword_integration', 'headings', 'readability'],
            'additional_instructions': [],
            'tone': 'informative and engaging',
            'keyword_usage': 'natural'
        }
    
    def _generate_seo_content(self, context: Dict, strategy: Dict, iteration: int) -> str:
        """Generate SEO-optimized content"""
        topic = context['context']['topic']
        keywords = context['context']['target_keywords']
        content_type = context['context']['content_type']
        audience = context['context']['target_audience']
        
        prompt = f"""Create an SEO-optimized {content_type} about: {topic}

TARGET KEYWORDS: {', '.join(keywords)}
TARGET AUDIENCE: {audience}

SEO REQUIREMENTS:
- Length: 1500-2500 words
- Include exactly 1 H1 heading (# Title)
- Include 4-6 H2 headings (## Section)
- Include 2-3 H3 subheadings (### Subsection)
- Target keyword density: 1-2%
- Use keywords naturally in headings and throughout content
- Include 3-5 internal links (use placeholder URLs like [related article](/link))
- Write in clear, readable language (Flesch score 60-80)
- Include semantic/LSI keywords related to the topic
- Format: Use Markdown with proper headings

CONTENT STRUCTURE:
1. Engaging introduction with main keyword
2. Clear H2 sections covering key aspects
3. Detailed explanations with examples
4. Actionable insights or tips
5. Conclusion with call-to-action

TONE: {strategy['tone']}
KEYWORD USAGE: {strategy['keyword_usage']}
"""
        
        # Add adaptive instructions
        if strategy['additional_instructions']:
            prompt += f"\n\nIMPROVEMENT FOCUS:\n"
            for instruction in strategy['additional_instructions']:
                prompt += f"- {instruction}\n"
        
        if iteration > 1:
            prompt += f"\n\nThis is iteration {iteration}. Address weak SEO areas from previous attempts."
        
        # Generate
        response = self.llm.generate(
            prompt=prompt,
            temperature=strategy['temperature']
        )
        
        return response.strip()
    
    def _adapt_seo_strategy(self, current_strategy: Dict, feedback: Dict) -> Dict:
        """Adapt strategy based on SEO feedback"""
        new_strategy = current_strategy.copy()
        
        # Identify weak areas
        weak_areas = self.feedback_sim.get_weak_areas(feedback, threshold=0.7)
        
        # SEO-specific improvements
        improvement_map = {
            'keyword_density': 'Increase keyword usage naturally (target: 1-2% density)',
            'content_length': 'Expand content to 1500-2500 words with more detailed explanations',
            'readability': 'Simplify language and use shorter sentences',
            'headings': 'Add more H2 and H3 headings with keywords',
            'internal_links': 'Add 3-5 internal links to related content',
            'semantic_keywords': 'Include more related/LSI keywords naturally',
            'meta_optimization': 'Improve first paragraph for meta description'
        }
        
        new_strategy['additional_instructions'] = [
            improvement_map[area] for area in weak_areas if area in improvement_map
        ]
        
        # Adjust keyword usage strategy based on density
        if feedback.get('keyword_density', 0) < 0.5:
            new_strategy['keyword_usage'] = 'increase frequency'
        elif feedback.get('keyword_density', 0) > 0.9:
            new_strategy['keyword_usage'] = 'reduce and make more natural'
        
        # Adjust temperature for variety
        if len(self.iteration_history) > 2:
            recent_scores = [h['score'] for h in self.iteration_history[-2:]]
            if abs(recent_scores[-1] - recent_scores[-2]) < 0.05:
                new_strategy['temperature'] = min(0.9, current_strategy['temperature'] + 0.1)
        
        return new_strategy
    
    def _display_seo_results(self, results: Dict):
        """Display SEO-optimized results"""
        console.print("\n[bold magenta]📊 SEO Optimization Results[/bold magenta]\n")
        
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Topic", results['topic'])
        table.add_row("Keywords", ', '.join(results['target_keywords']))
        table.add_row("Iterations", str(results['iterations']))
        table.add_row("SEO Score", f"{results['final_score']:.3f}")
        table.add_row("Predicted SERP Position", f"#{results['predicted_serp_position']}")
        
        if len(self.iteration_history) > 0:
            improvement = results['final_score'] - self.iteration_history[0]['score']
            table.add_row("Score Improvement", f"+{improvement:.3f}")
        
        console.print(table)
        
        # Content preview
        console.print("\n[bold cyan]📝 Optimized Content Preview:[/bold cyan]")
        preview = results['final_content'][:500] + "..." if len(results['final_content']) > 500 else results['final_content']
        console.print(f"[white]{preview}[/white]\n")
        
        # Meta description
        analyzer = SEOAnalyzer()
        meta_desc, meta_score = analyzer.analyze_meta_description(results['final_content'])
        console.print(f"[bold cyan]🔍 Meta Description:[/bold cyan]")
        console.print(f"[white]{meta_desc}[/white]")
        console.print(f"[dim](Score: {meta_score:.2f})[/dim]\n")


def main():
    """CLI entry point for SEO optimizer"""
    import argparse
    
    parser = argparse.ArgumentParser(description="SEO Content Optimizer")
    parser.add_argument('--topic', type=str, required=True, help='Content topic')
    parser.add_argument('--keywords', type=str, required=True, help='Target keywords (comma-separated)')
    parser.add_argument('--audience', type=str, default='general readers', help='Target audience')
    parser.add_argument('--type', type=str, default='blog post', help='Content type')
    parser.add_argument('--iterations', type=int, default=10, help='Max iterations')
    parser.add_argument('--threshold', type=float, default=0.85, help='Target SEO score')
    parser.add_argument('--model', type=str, default='qwen2.5-coder:14b', help='LLM model')
    parser.add_argument('--verbose', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    # Parse keywords
    keywords = [k.strip() for k in args.keywords.split(',')]
    
    # Run optimization
    optimizer = SEOContentOptimizer(
        model=args.model,
        max_iterations=args.iterations,
        threshold=args.threshold,
        verbose=args.verbose
    )
    
    results = optimizer.optimize_for_seo(
        topic=args.topic,
        target_keywords=keywords,
        target_audience=args.audience,
        content_type=args.type
    )
    
    if 'error' not in results:
        console.print("[bold green]✅ SEO optimization complete![/bold green]")
        console.print(f"[cyan]Full content saved to optimization_log.json[/cyan]")


if __name__ == '__main__':
    main()
