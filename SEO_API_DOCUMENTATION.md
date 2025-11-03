# SEO Content Optimizer - API Documentation

## Overview
Commercial-grade SEO content optimizer powered by local LLMs. Generates and optimizes content for search engine rankings with real-time SEO metrics and SERP position predictions.

---

## 🚀 Quick Start

### Installation
```bash
pip install -r requirements.txt
```

### Basic Usage
```python
from seo_content_optimizer import SEOContentOptimizer

optimizer = SEOContentOptimizer(
    model="qwen2.5-coder:14b",
    max_iterations=10,
    threshold=0.85
)

results = optimizer.optimize_for_seo(
    topic="Best Project Management Tools for Remote Teams",
    target_keywords=["project management", "remote teams", "collaboration"],
    target_audience="remote team managers",
    content_type="blog post"
)

print(f"SEO Score: {results['final_score']:.2f}")
print(f"SERP Position: #{results['predicted_serp_position']}")
```

---

## 📊 Core Classes

### 1. SEOContentOptimizer

Main optimizer class for SEO content generation.

#### Constructor
```python
SEOContentOptimizer(
    model: str = "qwen2.5-coder:14b",
    max_iterations: int = 10,
    threshold: float = 0.85,
    verbose: bool = False
)
```

**Parameters:**
- `model`: LLM model name (Ollama model)
- `max_iterations`: Maximum optimization iterations
- `threshold`: Target SEO score (0.0-1.0)
- `verbose`: Enable detailed logging

#### optimize_for_seo()
```python
optimize_for_seo(
    topic: str,
    target_keywords: List[str],
    target_audience: str = "general readers",
    content_type: str = "blog post"
) -> Dict
```

**Parameters:**
- `topic`: Content topic/title
- `target_keywords`: List of target SEO keywords
- `target_audience`: Target audience description
- `content_type`: Type of content (blog post, guide, article, product page)

**Returns:**
```python
{
    'topic': str,
    'target_keywords': List[str],
    'final_content': str,              # Optimized content
    'final_score': float,               # Final SEO score
    'iterations': int,                  # Iterations used
    'iteration_history': List[Dict],    # Full history
    'predicted_serp_position': int      # Predicted Google ranking
}
```

---

### 2. SEOAnalyzer

Analyzes content for SEO metrics.

#### analyze_keyword_density()
```python
analyze_keyword_density(
    content: str,
    target_keywords: List[str]
) -> float
```

Returns keyword density score (0.0-1.0). Optimal density: 1-2%.

#### analyze_content_length()
```python
analyze_content_length(content: str) -> float
```

Returns length score (0.0-1.0). Optimal: 1500-2500 words.

#### analyze_headings()
```python
analyze_headings(content: str) -> float
```

Returns heading structure score (0.0-1.0).
- 1 H1 heading required
- 3-8 H2 headings recommended
- H3 headings optional

#### analyze_internal_links()
```python
analyze_internal_links(content: str) -> float
```

Returns linking score (0.0-1.0). Optimal: 2-5 links per 500 words.

#### analyze_semantic_keywords()
```python
analyze_semantic_keywords(content: str, topic: str) -> float
```

Returns semantic keyword coverage (LSI keywords).

#### predict_serp_position()
```python
predict_serp_position(
    content: str,
    target_keywords: List[str]
) -> int
```

Returns predicted SERP position (1-100).

---

### 3. SEOFeedbackSimulator

Enhanced feedback with SEO-specific metrics.

#### evaluate()
```python
evaluate(
    content: str,
    target_keywords: List[str],
    topic: str
) -> Dict[str, float]
```

**Returns:**
```python
{
    'keyword_density': float,           # 0.0-1.0
    'content_length': float,            # 0.0-1.0
    'readability': float,               # 0.0-1.0
    'headings': float,                  # 0.0-1.0
    'internal_links': float,            # 0.0-1.0
    'semantic_keywords': float,         # 0.0-1.0
    'meta_optimization': float,         # 0.0-1.0
    'composite_score': float,           # Weighted average
    'predicted_serp_position': int      # 1-100
}
```

#### get_weak_areas()
```python
get_weak_areas(
    metrics: Dict[str, float],
    threshold: float = 0.7
) -> List[str]
```

Returns list of metrics below threshold.

---

## 🎯 SEO Metrics Explained

### Metric Weights
```python
{
    'keyword_density': 0.20,      # Keyword usage frequency
    'content_length': 0.15,       # Word count optimization
    'readability': 0.15,          # Flesch reading ease
    'headings': 0.15,             # Heading structure
    'internal_links': 0.10,       # Link density
    'semantic_keywords': 0.15,    # LSI keyword coverage
    'meta_optimization': 0.10     # Meta description quality
}
```

### Scoring Guidelines

#### Keyword Density
- **1.0**: 1-2% density (optimal)
- **0.7**: 0.5-1% or 2.5-3.5% (acceptable)
- **<0.5**: Too low or too high

#### Content Length
- **1.0**: 1500-2500 words (optimal for SEO)
- **0.8**: 1000-1500 or 2500-3000 words
- **0.6**: 700-1000 or 3000-3500 words

#### Headings
- **1.0**: 1 H1 + 3-8 H2 + H3s
- **0.6**: Missing H1 or too few H2s
- **0.2**: Poor structure

#### Internal Links
- **1.0**: 2-5 links per 500 words
- **0.7**: 1-2 or 5-7 links per 500 words
- **0.4**: Some links present

---

## 🔧 Advanced Usage

### Custom Content Types

```python
# Blog Post
results = optimizer.optimize_for_seo(
    topic="10 Best Marketing Automation Tools",
    target_keywords=["marketing automation", "email marketing"],
    content_type="listicle blog post"
)

# Product Page
results = optimizer.optimize_for_seo(
    topic="Enterprise CRM Software",
    target_keywords=["CRM software", "sales automation"],
    content_type="product landing page"
)

# Tutorial
results = optimizer.optimize_for_seo(
    topic="How to Build a REST API with Python",
    target_keywords=["python API", "REST tutorial"],
    content_type="step-by-step guide"
)

# Comparison
results = optimizer.optimize_for_seo(
    topic="Shopify vs WooCommerce Comparison",
    target_keywords=["ecommerce platform", "online store"],
    content_type="comparison article"
)
```

### Accessing Iteration History

```python
results = optimizer.optimize_for_seo(...)

# Analyze improvement over time
for iteration in results['iteration_history']:
    print(f"Iteration {iteration['iteration']}:")
    print(f"  Score: {iteration['score']:.3f}")
    print(f"  SERP: #{iteration['metrics']['predicted_serp_position']}")
    print(f"  Keyword Density: {iteration['metrics']['keyword_density']:.2f}")
```

### Custom Thresholds

```python
# High-quality content (stricter)
optimizer = SEOContentOptimizer(threshold=0.90, max_iterations=15)

# Quick optimization (faster)
optimizer = SEOContentOptimizer(threshold=0.75, max_iterations=5)

# Balanced (default)
optimizer = SEOContentOptimizer(threshold=0.85, max_iterations=10)
```

---

## 🖥️ CLI Usage

### Command Line Interface
```bash
# Basic usage
python seo_content_optimizer.py \
    --topic "Best Python Libraries for Data Science" \
    --keywords "python libraries,data science,machine learning" \
    --audience "data scientists and analysts"

# Custom parameters
python seo_content_optimizer.py \
    --topic "Complete Guide to Docker Containers" \
    --keywords "docker,containers,devops" \
    --audience "software developers" \
    --type "comprehensive guide" \
    --iterations 12 \
    --threshold 0.88 \
    --verbose

# Product page
python seo_content_optimizer.py \
    --topic "AI-Powered Email Marketing Platform" \
    --keywords "email marketing,marketing automation,AI" \
    --type "product page" \
    --iterations 8
```

### CLI Parameters
- `--topic`: Content topic (required)
- `--keywords`: Comma-separated keywords (required)
- `--audience`: Target audience (default: "general readers")
- `--type`: Content type (default: "blog post")
- `--iterations`: Max iterations (default: 10)
- `--threshold`: Target score (default: 0.85)
- `--model`: LLM model (default: "qwen2.5-coder:14b")
- `--verbose`: Enable verbose output

---

## 📈 Output Format

### Console Output
```
🚀 SEO Content Optimization
Topic: Best Project Management Tools
Keywords: project management, remote teams
Content Type: blog post

🎯 Iteration 1/10
📊 SEO Score: 0.72
🎯 Predicted SERP Position: #28
   Keyword Density: 0.65 | Length: 0.80 | Headings: 0.75
   Links: 0.60 | Semantic: 0.70 | Meta: 0.85
⚠️  Weak areas: keyword_density, internal_links

✨ New best score: 0.72 (SERP #28)
🔄 Adapting SEO strategy...

[... iterations continue ...]

✅ Target achieved at iteration 7!
Final Score: 0.87 | SERP Position: #3
```

### JSON Log (optimization_log.json)
```json
{
    "timestamp": "2025-11-03T10:30:00",
    "topic": "Best Project Management Tools",
    "target_keywords": ["project management", "remote teams"],
    "final_score": 0.87,
    "predicted_serp_position": 3,
    "iterations": 7,
    "final_content": "# Best Project Management Tools...",
    "iteration_history": [...]
}
```

---

## 🧪 Testing

### Run Examples
```bash
# Basic SEO optimization
python examples/example_seo_optimizer.py

# Blog post example
python examples/example_seo_optimizer.py --example blog

# Product page example
python examples/example_seo_optimizer.py --example product
```

### Unit Tests
```bash
# Test SEO analyzer
pytest tests/test_seo_analyzer.py

# Test feedback simulator
pytest tests/test_seo_feedback.py

# Full test suite
pytest tests/ -v
```

---

## 🎨 Integration Examples

### Web API Integration
```python
from flask import Flask, request, jsonify
from seo_content_optimizer import SEOContentOptimizer

app = Flask(__name__)
optimizer = SEOContentOptimizer()

@app.route('/api/optimize', methods=['POST'])
def optimize_content():
    data = request.json
    results = optimizer.optimize_for_seo(
        topic=data['topic'],
        target_keywords=data['keywords'],
        target_audience=data.get('audience', 'general readers'),
        content_type=data.get('type', 'blog post')
    )
    return jsonify(results)

if __name__ == '__main__':
    app.run(port=5000)
```

### Batch Processing
```python
import pandas as pd
from seo_content_optimizer import SEOContentOptimizer

# Load topics from CSV
topics_df = pd.read_csv('content_topics.csv')
optimizer = SEOContentOptimizer(threshold=0.80)

results = []
for _, row in topics_df.iterrows():
    result = optimizer.optimize_for_seo(
        topic=row['topic'],
        target_keywords=row['keywords'].split(','),
        target_audience=row['audience']
    )
    results.append(result)

# Save results
results_df = pd.DataFrame(results)
results_df.to_csv('optimized_content.csv', index=False)
```

### WordPress Plugin Integration
```python
import requests

def publish_to_wordpress(content: str, title: str, keywords: List[str]):
    """Publish optimized content to WordPress"""
    wp_api = "https://yoursite.com/wp-json/wp/v2/posts"
    
    post_data = {
        'title': title,
        'content': content,
        'status': 'draft',
        'meta': {
            'yoast_focus_keyword': keywords[0]  # Yoast SEO
        }
    }
    
    response = requests.post(
        wp_api,
        json=post_data,
        auth=('username', 'app_password')
    )
    
    return response.json()

# Optimize and publish
results = optimizer.optimize_for_seo(...)
publish_to_wordpress(
    results['final_content'],
    results['topic'],
    results['target_keywords']
)
```

---

## 🔍 Troubleshooting

### Model Not Available
```python
# Check Ollama models
import subprocess
subprocess.run(['ollama', 'list'])

# Pull model if missing
subprocess.run(['ollama', 'pull', 'qwen2.5-coder:14b'])
```

### Low SEO Scores
- Increase `max_iterations` (e.g., 15-20)
- Lower `threshold` temporarily
- Check target keywords are relevant
- Review weak areas in feedback

### Content Too Short/Long
Optimizer automatically adjusts based on feedback. If persistent:
```python
# Force length in strategy
optimizer._initialize_seo_strategy()['additional_instructions'].append(
    "Generate exactly 2000 words"
)
```

---

## 📊 Performance Benchmarks

### Average Results (qwen2.5-coder:14b)
- **SEO Score**: 0.82-0.88
- **SERP Position**: #3-#12
- **Iterations**: 5-8
- **Time per iteration**: 15-30 seconds
- **Total time**: 2-5 minutes

### Model Comparison
| Model | SEO Score | Speed | Quality |
|-------|-----------|-------|---------|
| qwen2.5-coder:14b | 0.85 | Medium | High |
| qwen2.5-coder:7b | 0.78 | Fast | Medium |
| qwen3-coder:30b | 0.88 | Slow | Very High |

---

## 💡 Best Practices

1. **Keyword Research**: Use real keyword research tools (Ahrefs, SEMrush) before optimization
2. **Target Audience**: Be specific about audience (not just "general readers")
3. **Content Type**: Match type to search intent (informational, commercial, navigational)
4. **Iteration Limit**: Start with 10, increase if needed
5. **Review Output**: Always human-review AI-generated content
6. **Update Regularly**: Re-optimize content every 3-6 months

---

## 📝 License
MIT License - See LICENSE file for details

## 🤝 Support
For issues or questions, please open a GitHub issue or contact support.
