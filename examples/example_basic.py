"""
Basic example of using the Adaptive Content Optimizer
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from adaptive_optimizer import AdaptiveOptimizer


def main():
    """Run basic optimization example"""
    
    # Initialize optimizer
    optimizer = AdaptiveOptimizer(
        model='qwen2.5-coder:14b',
        max_iterations=5,
        threshold=0.85,
        verbose=True
    )
    
    # Run optimization
    results = optimizer.optimize(
        product="Smart Fitness Tracker",
        target_audience="health-conscious professionals"
    )
    
    # Display results
    print("\n" + "="*80)
    print("OPTIMIZATION COMPLETE")
    print("="*80)
    print(f"Product: {results['product']}")
    print(f"Iterations: {results['iterations']}")
    print(f"Final Score: {results['final_score']:.3f}")
    print(f"\nFinal Content:\n{results['final_content']}")
    print("="*80)


if __name__ == '__main__':
    main()
