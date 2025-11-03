"""
Example: Comparing different models
"""

from adaptive_optimizer import AdaptiveOptimizer
from config import MODELS
import time


def benchmark_model(model_name, product, audience):
    """
    Benchmark a single model
    
    Args:
        model_name: Name of the model to test
        product: Product description
        audience: Target audience
        
    Returns:
        Benchmark results
    """
    print(f"\n{'='*80}")
    print(f"Testing Model: {model_name}")
    print(f"{'='*80}\n")
    
    start_time = time.time()
    
    optimizer = AdaptiveOptimizer(
        model=model_name,
        max_iterations=5,
        threshold=0.85,
        verbose=False
    )
    
    results = optimizer.optimize(product=product, target_audience=audience)
    
    end_time = time.time()
    duration = end_time - start_time
    
    return {
        'model': model_name,
        'iterations': results['iterations'],
        'final_score': results['final_score'],
        'duration': duration,
        'final_content': results['final_content']
    }


def main():
    """Compare multiple models"""
    
    product = "Wireless Noise-Cancelling Headphones"
    audience = "remote workers and commuters"
    
    # Models to compare
    models_to_test = [
        'qwen2.5-coder:7b',   # Fast
        'qwen2.5-coder:14b',  # Balanced
        # 'deepseek-r1:8b',   # Uncomment if you have this model
    ]
    
    print("="*80)
    print("MULTI-MODEL COMPARISON")
    print("="*80)
    print(f"Product: {product}")
    print(f"Audience: {audience}")
    print("="*80)
    
    results = []
    
    for model in models_to_test:
        try:
            result = benchmark_model(model, product, audience)
            results.append(result)
        except Exception as e:
            print(f"Error testing {model}: {e}")
            continue
    
    # Display comparison
    print("\n" + "="*80)
    print("COMPARISON RESULTS")
    print("="*80)
    
    print(f"\n{'Model':<25} {'Iterations':<12} {'Score':<10} {'Time (s)':<10}")
    print("-" * 80)
    
    for result in results:
        print(f"{result['model']:<25} {result['iterations']:<12} "
              f"{result['final_score']:<10.3f} {result['duration']:<10.1f}")
    
    # Find best model
    best_model = max(results, key=lambda x: x['final_score'])
    fastest_model = min(results, key=lambda x: x['duration'])
    
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Best Quality: {best_model['model']} (score: {best_model['final_score']:.3f})")
    print(f"Fastest: {fastest_model['model']} (time: {fastest_model['duration']:.1f}s)")
    print("="*80)


if __name__ == '__main__':
    main()
