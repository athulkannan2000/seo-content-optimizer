"""
Unit tests for FeedbackSimulator
"""

import pytest
from feedback_simulator import FeedbackSimulator


class TestFeedbackSimulator:
    """Test suite for FeedbackSimulator"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.simulator = FeedbackSimulator()
    
    def test_evaluate_returns_all_metrics(self):
        """Test that evaluate returns all expected metrics"""
        content = "This is a test product description with amazing features."
        metrics = self.simulator.evaluate(content)
        
        assert 'readability' in metrics
        assert 'engagement' in metrics
        assert 'sentiment' in metrics
        assert 'clarity' in metrics
        assert 'composite_score' in metrics
    
    def test_readability_score_range(self):
        """Test that readability scores are in valid range"""
        content = "Simple short sentences. Easy to read. Clear message."
        metrics = self.simulator.evaluate(content)
        
        assert 0.0 <= metrics['readability'] <= 1.0
    
    def test_engagement_with_keywords(self):
        """Test engagement score increases with power words"""
        basic_content = "This is a product description."
        enhanced_content = "Discover the amazing, revolutionary product that will transform your life!"
        
        basic_metrics = self.simulator.evaluate(basic_content)
        enhanced_metrics = self.simulator.evaluate(enhanced_content)
        
        assert enhanced_metrics['engagement'] > basic_metrics['engagement']
    
    def test_sentiment_positive_bias(self):
        """Test sentiment detection for positive content"""
        positive_content = "This excellent product is amazing and wonderful!"
        negative_content = "This terrible product is awful and disappointing."
        
        positive_metrics = self.simulator.evaluate(positive_content)
        negative_metrics = self.simulator.evaluate(negative_content)
        
        assert positive_metrics['sentiment'] > negative_metrics['sentiment']
    
    def test_clarity_sentence_length(self):
        """Test clarity based on sentence structure"""
        clear_content = "This product has three benefits. First, it saves time. Second, it reduces costs. Third, it improves quality."
        unclear_content = "This product has numerous benefits including but not limited to saving time and reducing costs while simultaneously improving quality and enhancing user experience."
        
        clear_metrics = self.simulator.evaluate(clear_content)
        unclear_metrics = self.simulator.evaluate(unclear_content)
        
        # Clear content should have better clarity score
        assert clear_metrics['clarity'] >= unclear_metrics['clarity']
    
    def test_composite_score_calculation(self):
        """Test composite score is weighted average"""
        content = "Test content with good readability and engagement."
        metrics = self.simulator.evaluate(content)
        
        # Composite should be between min and max individual scores
        individual_scores = [
            metrics['readability'],
            metrics['engagement'],
            metrics['sentiment'],
            metrics['clarity']
        ]
        
        assert min(individual_scores) <= metrics['composite_score'] <= max(individual_scores)
    
    def test_get_weak_areas(self):
        """Test identification of weak areas"""
        metrics = {
            'readability': 0.9,
            'engagement': 0.6,
            'sentiment': 0.5,
            'clarity': 0.8,
            'composite_score': 0.7
        }
        
        weak_areas = self.simulator.get_weak_areas(metrics, threshold=0.7)
        
        assert 'engagement' in weak_areas
        assert 'sentiment' in weak_areas
        assert 'readability' not in weak_areas
        assert 'composite_score' not in weak_areas
    
    def test_feedback_summary_generation(self):
        """Test feedback summary string generation"""
        content = "Test product with amazing features."
        metrics = self.simulator.evaluate(content)
        
        summary = self.simulator.generate_feedback_summary(metrics)
        
        assert isinstance(summary, str)
        assert 'Composite Score' in summary
        assert 'Readability' in summary


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
