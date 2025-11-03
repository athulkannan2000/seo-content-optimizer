"""
Feedback Simulator - Evaluates content quality using multiple metrics
"""

import re
import textstat
import numpy as np
from typing import Dict
from config import METRIC_WEIGHTS, ENGAGEMENT_KEYWORDS, POWER_WORDS


class FeedbackSimulator:
    """Simulates user feedback for generated content"""
    
    def __init__(self, weights: Dict[str, float] = None):
        self.weights = weights or METRIC_WEIGHTS
        
    def evaluate(self, content: str) -> Dict[str, float]:
        """
        Evaluate content across multiple dimensions
        
        Args:
            content: Text content to evaluate
            
        Returns:
            Dictionary of metric scores (0.0-1.0)
        """
        metrics = {
            'readability': self._calculate_readability(content),
            'engagement': self._calculate_engagement(content),
            'sentiment': self._calculate_sentiment(content),
            'clarity': self._calculate_clarity(content)
        }
        
        # Calculate composite score
        metrics['composite_score'] = sum(
            metrics[key] * self.weights[key]
            for key in self.weights.keys()
        )
        
        return metrics
    
    def _calculate_readability(self, content: str) -> float:
        """
        Calculate readability score using Flesch Reading Ease
        
        Returns:
            Normalized score (0.0-1.0)
        """
        try:
            # Flesch Reading Ease: 0-100 (higher is easier)
            flesch_score = textstat.flesch_reading_ease(content)
            
            # Normalize to 0-1 (target: 60-80 for marketing content)
            if flesch_score >= 80:
                return 1.0
            elif flesch_score >= 60:
                return 0.8 + (flesch_score - 60) / 100
            elif flesch_score >= 40:
                return 0.5 + (flesch_score - 40) / 66.67
            else:
                return max(0.0, flesch_score / 80)
                
        except Exception:
            return 0.5  # Default if calculation fails
    
    def _calculate_engagement(self, content: str) -> float:
        """
        Simulate engagement potential based on keyword analysis
        
        Returns:
            Normalized score (0.0-1.0)
        """
        content_lower = content.lower()
        
        # Count engagement keywords
        engagement_count = sum(
            1 for keyword in ENGAGEMENT_KEYWORDS
            if keyword in content_lower
        )
        
        # Count power words
        power_count = sum(
            1 for word in POWER_WORDS
            if word in content_lower
        )
        
        # Check for questions (engagement technique)
        question_count = content.count('?')
        
        # Check for numbers (specificity)
        number_count = len(re.findall(r'\d+', content))
        
        # Calculate score
        total_score = (
            engagement_count * 0.15 +
            power_count * 0.10 +
            question_count * 0.05 +
            number_count * 0.05
        )
        
        # Normalize to 0-1
        return min(1.0, total_score)
    
    def _calculate_sentiment(self, content: str) -> float:
        """
        Calculate sentiment score (positive bias for marketing)
        
        Returns:
            Normalized score (0.0-1.0)
        """
        # Simple lexicon-based sentiment
        positive_words = [
            'great', 'excellent', 'amazing', 'wonderful', 'fantastic',
            'perfect', 'best', 'love', 'enjoy', 'happy', 'beautiful',
            'innovative', 'premium', 'quality', 'reliable', 'trusted'
        ]
        
        negative_words = [
            'bad', 'poor', 'terrible', 'awful', 'hate', 'worst',
            'disappointing', 'cheap', 'broken', 'difficult', 'complicated'
        ]
        
        content_lower = content.lower()
        
        pos_count = sum(1 for word in positive_words if word in content_lower)
        neg_count = sum(1 for word in negative_words if word in content_lower)
        
        # Calculate sentiment ratio
        total = pos_count + neg_count
        if total == 0:
            return 0.6  # Neutral default
        
        sentiment = pos_count / total
        return sentiment
    
    def _calculate_clarity(self, content: str) -> float:
        """
        Calculate clarity based on sentence structure and length
        
        Returns:
            Normalized score (0.0-1.0)
        """
        sentences = re.split(r'[.!?]+', content)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if not sentences:
            return 0.0
        
        # Average sentence length (words)
        avg_sentence_length = np.mean([
            len(s.split()) for s in sentences
        ])
        
        # Ideal: 15-20 words per sentence for marketing
        if 15 <= avg_sentence_length <= 20:
            length_score = 1.0
        elif 10 <= avg_sentence_length < 15:
            length_score = 0.8
        elif 20 < avg_sentence_length <= 25:
            length_score = 0.8
        else:
            length_score = 0.5
        
        # Check for bullet points or lists (clarity enhancer)
        has_structure = bool(re.search(r'[-•*]\s', content))
        structure_bonus = 0.1 if has_structure else 0.0
        
        return min(1.0, length_score + structure_bonus)
    
    def get_weak_areas(self, metrics: Dict[str, float], threshold: float = 0.7) -> list[str]:
        """
        Identify areas that need improvement
        
        Args:
            metrics: Evaluation metrics
            threshold: Minimum acceptable score
            
        Returns:
            List of weak metric names
        """
        return [
            metric for metric, score in metrics.items()
            if metric != 'composite_score' and score < threshold
        ]
    
    def generate_feedback_summary(self, metrics: Dict[str, float]) -> str:
        """
        Generate human-readable feedback summary
        
        Args:
            metrics: Evaluation metrics
            
        Returns:
            Formatted feedback string
        """
        weak_areas = self.get_weak_areas(metrics)
        
        summary = f"📊 Composite Score: {metrics['composite_score']:.2f}\n"
        summary += f"   Readability: {metrics['readability']:.2f} | "
        summary += f"Engagement: {metrics['engagement']:.2f} | "
        summary += f"Sentiment: {metrics['sentiment']:.2f} | "
        summary += f"Clarity: {metrics['clarity']:.2f}\n"
        
        if weak_areas:
            summary += f"⚠️  Weak areas: {', '.join(weak_areas)}"
        else:
            summary += "✅ All metrics above threshold!"
        
        return summary
