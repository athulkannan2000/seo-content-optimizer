"""
Example: Using custom evaluation metrics
"""

import re
from adaptive_optimizer import AdaptiveOptimizer
from feedback_simulator import FeedbackSimulator


class CustomFeedbackSimulator(FeedbackSimulator):
    """Extended feedback simulator with custom metrics"""
    
    def __init__(self, weights=None):
        # Add custom metric to weights
        custom_weights = {
            'readability': 0.20,
            'engagement': 0.30,
            'sentiment': 0.15,
            'clarity': 0.15,
            'seo_score': 0.20  # New custom metric
        }
        super().__init__(weights=custom_weights)
    
    def evaluate(self, content):
        """Override evaluate to include custom metric"""
        # Get base metrics
        metrics = super().evaluate(content)
        
        # Add custom SEO score
        metrics['seo_score'] = self._calculate_seo_score(content)
        
        # Recalculate composite score with new metric
        metrics['composite_score'] = sum(
            metrics[key] * self.weights[key]
            for key in self.weights.keys()
        )
        
        return metrics
    
    def _calculate_seo_score(self, content):
        """
        Calculate SEO-friendliness score
        
        Factors:
        - Keyword density (2-3% is optimal)
        - Title case usage
        - Length (100-150 words optimal)
        - Meta-description friendly
        """
        words = content.split()
        word_count = len(words)
        
        # Length score (100-150 words optimal)
        if 100 <= word_count <= 150:
            length_score = 1.0
        elif 80 <= word_count < 100 or 150 < word_count <= 180:
            length_score = 0.8
        else:
            length_score = 0.5
        
        # Title case usage (good for headings)
        title_case_count = sum(1 for word in words if word[0].isupper())
        title_case_ratio = title_case_count / word_count if word_count > 0 else 0
        title_score = min(1.0, title_case_ratio * 5)  # Normalize
        
        # Keyword density (assuming product name is main keyword)
        # This is simplified - in real SEO, you'd track specific keywords
        unique_words = len(set(word.lower() for word in words))
        keyword_density = 1 - (unique_words / word_count) if word_count > 0 else 0
        density_score = min(1.0, keyword_density * 10)
        
        # Combine scores
        seo_score = (length_score * 0.4 + title_score * 0.3 + density_score * 0.3)
        
        return seo_score


def main():
    """Run optimization with custom metrics"""
    
    print("Running optimization with custom SEO metrics...\n")
    
    # Create optimizer with custom feedback simulator
    optimizer = AdaptiveOptimizer(
        model='qwen2.5-coder:14b',
        max_iterations=5,
        threshold=0.85,
        verbose=True
    )
    
    # Replace feedback simulator with custom one
    optimizer.feedback_sim = CustomFeedbackSimulator()
    
    # Run optimization
    results = optimizer.optimize(
        product="Organic Green Tea",
        target_audience="health-conscious tea enthusiasts"
    )
    
    # Display SEO-specific results
    print("\n" + "="*80)
    print("SEO METRICS ANALYSIS")
    print("="*80)
    
    for i, history in enumerate(results['iteration_history'], 1):
        metrics = history['metrics']
        print(f"\nIteration {i}:")
        print(f"  SEO Score: {metrics.get('seo_score', 0):.3f}")
        print(f"  Composite: {metrics['composite_score']:.3f}")
    
    print("\n" + "="*80)


if __name__ == '__main__':
    main()
